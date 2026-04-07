#!/usr/bin/env python3
"""
Process a folder/zip of scraped health-education JSON files into cleaned datasets
for RAG and fine-tuning.

Input JSON schema expected:
{
  "title": str,
  "url": str,
  "crawled_at": str,
  "language": str,
  "text": str
}

Outputs:
- rag_documents.jsonl         Cleaned full documents with metadata
- rag_chunks.jsonl            Chunked passages for embedding / retrieval
- finetune_chat.jsonl         Heuristic chat-format instruction examples
- finetune_pairs.csv          Flat instruction/response pairs
- doc_manifest.csv            Per-document metadata and quality flags
- excluded_docs.jsonl         Documents excluded from main corpora
- processing_report.json      Summary stats

Usage examples:
  python process_tdmu_json_corpus.py --input /path/to/json_dir --output /path/to/out
  python process_tdmu_json_corpus.py --input /path/to/filejson.zip --output /path/to/out
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import sys
import textwrap
import zipfile
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple
from urllib.parse import urlparse


NAVIGATION_PATTERNS = [
    r"^trang chủ\s*/?$",
    r"^phòng tin tức\s*/?$",
    r"^tờ thông tin\s*/?$",
    r"^chi tiết\s*/?$",
    r"^tải xuống pdf$",
    r"^en espa[ñn]ol$",
    r"^bằng tiếng anh$",
    r"^cũng có bản tiếng tây ban nha$",
    r"^tuyên bố miễn trừ trách nhiệm$",
    r"^điều khoản và điều kiện$",
    r"^chính sách bảo mật$",
    r"^sơ đồ trang web$",
    r"^quản lý cookie$",
    r"^bản in lại$",
    r"^reprints$",
    r"^acknowledgments$",
    r"^other references$",
    r"^for more information$",
    r"^more information$",
    r"^đứng đầu$",
    r"^back to top$",
    r"^was this page helpful\??$",
    r"^yes$",
    r"^partly$",
    r"^no$",
    r"^related pages$",
    r"^resources$",
    r"^tài nguyên$",
    r"^find help$",
    r"^tìm chuyên gia$",
    r"^clinical trials$",
    r"^thử nghiệm lâm sàng$",
    r"^bài báo khoa học$",
    r"^nguồn$",
    r"^in$",
    r"^chia sẻ$",
    r"^sao chép bài viết vào clipboard$",
    r"^disponible en español$",
    r"^lecture en incrustation$",
    r"^lire$",
    r"^paramètres$",
    r"^transcription$",
    r"^incrustation$",
    r"^plein écran$",
]

QUESTION_HINTS = [
    "là gì",
    "làm thế nào",
    "khi nào",
    "tại sao",
    "được chẩn đoán như thế nào",
    "được điều trị như thế nào",
    "tôi có thể",
    "how can i",
    "what is",
    "what are",
    "how is",
    "what causes",
    "how do i",
]

TOPIC_KEYWORDS = {
    "stress_anxiety": ["căng thẳng", "lo âu", "anxiety", "stress", "panic", "hoảng sợ", "sợ hãi"],
    "depression_mood": ["trầm cảm", "rối loạn tâm trạng", "lưỡng cực", "mood", "depression"],
    "psychotherapy_help": ["liệu pháp", "tâm lý trị liệu", "psychotherapy", "tìm kiếm sự trợ giúp", "help"],
    "suicide_crisis": ["tự tử", "khủng hoảng", "suicide", "crisis", "tự làm hại"],
    "sleep": ["giấc ngủ", "sleep", "mất ngủ"],
    "exercise_physical_activity": ["tập thể dục", "hoạt động thể chất", "exercise", "physical activity"],
    "nutrition": ["chế độ ăn", "dinh dưỡng", "nutrition", "caffeine", "thực phẩm"],
    "adolescent_youth": ["thanh thiếu niên", "adolescent", "youth", "trẻ em", "children", "teen"],
    "neurodevelopment_other": ["adhd", "tự kỷ", "autism", "nhân cách", "personality", "cyclothymia"],
}

SAFE_DOMAIN_MAP = {
    "nimh.nih.gov": "nimh",
    "who.int": "who",
    "medlineplus.gov": "medlineplus",
    "cdc.gov": "cdc",
    "mayoclinic.org": "mayoclinic",
    "kidshealth.org": "kidshealth",
    "nccih.nih.gov": "nccih",
}


@dataclass
class Doc:
    doc_id: str
    file_name: str
    title: str
    url: str
    domain: str
    source_label: str
    crawled_at: str
    language: str
    topic: str
    audience: str
    risk_level: str
    raw_text_len: int
    cleaned_text_len: int
    quality_score: int
    status: str
    exclusion_reason: str
    cleaned_text: str


def sha1_text(s: str) -> str:
    return hashlib.sha1(s.encode("utf-8", errors="ignore")).hexdigest()[:16]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Process scraped JSON corpus for RAG and fine-tuning")
    p.add_argument("--input", required=True, help="Directory containing JSON files, or zip file")
    p.add_argument("--output", required=True, help="Output directory")
    p.add_argument("--chunk-size", type=int, default=1200, help="Approx chunk size in characters")
    p.add_argument("--chunk-overlap", type=int, default=180, help="Chunk overlap in characters")
    p.add_argument("--min-clean-len", type=int, default=600, help="Minimum cleaned text length to keep doc")
    return p.parse_args()


def list_json_files(input_path: Path, temp_dir: Path) -> List[Path]:
    if input_path.is_dir():
        return sorted(input_path.rglob("*.json"))
    if input_path.is_file() and input_path.suffix.lower() == ".zip":
        extract_dir = temp_dir / "unzipped"
        extract_dir.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(input_path, "r") as zf:
            zf.extractall(extract_dir)
        return sorted(extract_dir.rglob("*.json"))
    raise ValueError(f"Unsupported input path: {input_path}")


def normalize_whitespace(text: str) -> str:
    text = text.replace("\r", "\n")
    text = text.replace("\u00a0", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" ?\| ?", "\n", text)
    text = re.sub(r"\n{2,}", "\n", text)
    return text.strip()


def should_drop_line(line: str) -> bool:
    x = line.strip().lower()
    if not x:
        return True
    if len(x) <= 2 and x.isdigit():
        return True
    if re.match(r"^https?://", x):
        return True
    if re.match(r"^[©0-9\-–— ]+$", x) and len(x) < 12:
        return True
    for pat in NAVIGATION_PATTERNS:
        if re.match(pat, x, flags=re.IGNORECASE):
            return True
    if "utm_source=chatgpt.com" in x:
        return True
    if "link to external link policy" in x:
        return True
    if "liên kết này sẽ mở trong một tab mới" in x:
        return True
    if "gọi hoặc nhắn tin đến số 988" in x:
        return False
    # Drop pure navigation-like breadcrumbs
    if x.endswith("/") and len(x) < 60:
        return True
    return False


def clean_text(text: str) -> str:
    text = normalize_whitespace(text)
    lines = [ln.strip() for ln in text.split("\n")]
    kept: List[str] = []
    prev = None
    for ln in lines:
        if should_drop_line(ln):
            continue
        ln = re.sub(r"\s+", " ", ln).strip()
        if not ln:
            continue
        # Remove exact duplicates when adjacent
        if prev and ln.lower() == prev.lower():
            continue
        kept.append(ln)
        prev = ln
    text = "\n".join(kept)
    # Remove repeated labels and long menus
    text = re.sub(r"\n(?:xem thêm về chủ đề này tại:|các chủ đề sức khỏe liên quan|viện y tế quốc gia|tạp chí nih medlineplus)(?:\n.+){1,8}$", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\n(?:for more information|để biết thêm thông tin)(?:\n.+){1,20}$", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\n{2,}", "\n", text).strip()
    return text


def infer_topic(title: str, text: str) -> str:
    blob = f"{title}\n{text}".lower()
    scores: Dict[str, int] = {}
    for topic, kws in TOPIC_KEYWORDS.items():
        scores[topic] = sum(blob.count(kw) for kw in kws)
    best = max(scores.items(), key=lambda kv: kv[1])
    return best[0] if best[1] > 0 else "general_mental_health"


def infer_audience(title: str, text: str) -> str:
    blob = f"{title}\n{text}".lower()
    if any(x in blob for x in ["sinh viên", "đại học", "college", "university"]):
        return "college_students"
    if any(x in blob for x in ["thanh thiếu niên", "adolescent", "teen", "tuổi vị thành niên"]):
        return "adolescents"
    if any(x in blob for x in ["cha mẹ", "phụ huynh", "parents"]):
        return "parents"
    if any(x in blob for x in ["trẻ em", "children"]):
        return "children"
    return "general_public"


def infer_risk_level(topic: str, text: str) -> str:
    blob = text.lower()
    if any(x in blob for x in ["tự tử", "suicide", "self-harm", "tự làm hại", "khủng hoảng"]):
        return "high"
    if topic in {"stress_anxiety", "depression_mood", "psychotherapy_help"}:
        return "medium"
    return "low"


def quality_score(language: str, cleaned_text: str, domain: str, title: str) -> Tuple[int, str]:
    score = 100
    reasons: List[str] = []
    if language.lower() not in {"vi", "vi-vn"}:
        score -= 50
        reasons.append(f"non_vi_language:{language}")
    if len(cleaned_text) < 600:
        score -= 30
        reasons.append("too_short")
    if domain not in SAFE_DOMAIN_MAP:
        score -= 10
        reasons.append("unknown_domain")
    if "vimeo" in domain:
        score -= 60
        reasons.append("video_stub")
    if title.strip() == "":
        score -= 20
        reasons.append("missing_title")
    return max(score, 0), ";".join(reasons)


def chunk_text(text: str, target_size: int, overlap: int) -> List[str]:
    paras = [p.strip() for p in text.split("\n") if p.strip()]
    chunks: List[str] = []
    current = ""
    for para in paras:
        candidate = para if not current else current + "\n" + para
        if len(candidate) <= target_size:
            current = candidate
            continue
        if current:
            chunks.append(current)
        if len(para) <= target_size:
            current = para
        else:
            # split long paragraph by sentence-ish boundaries
            pieces = re.split(r"(?<=[\.!?。！？])\s+", para)
            cur2 = ""
            for piece in pieces:
                cand2 = piece if not cur2 else cur2 + " " + piece
                if len(cand2) <= target_size:
                    cur2 = cand2
                else:
                    if cur2:
                        chunks.append(cur2.strip())
                    cur2 = piece
            current = cur2.strip()
    if current:
        chunks.append(current)

    if overlap > 0 and len(chunks) > 1:
        overlapped: List[str] = []
        for i, ch in enumerate(chunks):
            if i == 0:
                overlapped.append(ch)
                continue
            prev_tail = chunks[i - 1][-overlap:]
            overlapped.append((prev_tail + "\n" + ch).strip())
        chunks = overlapped
    return [c.strip() for c in chunks if c.strip()]


def extract_qa_pairs(doc: Doc, max_pairs: int = 12) -> List[Dict[str, str]]:
    """Heuristic extraction for fine-tuning. Conservative by design."""
    lines = [ln.strip() for ln in doc.cleaned_text.split("\n") if ln.strip()]
    pairs: List[Dict[str, str]] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        low = line.lower()
        is_question_heading = line.endswith("?") or any(h in low for h in QUESTION_HINTS)
        if is_question_heading:
            answer_lines: List[str] = []
            j = i + 1
            while j < len(lines):
                nxt = lines[j]
                nxt_low = nxt.lower()
                if nxt.endswith("?") or any(h in nxt_low for h in QUESTION_HINTS):
                    break
                # stop on obvious section header of a few words
                if len(nxt.split()) <= 6 and re.match(r"^[A-ZÀ-ỴA-Za-zà-ỹ0-9 ,:\-–()]+$", nxt):
                    if answer_lines:
                        break
                answer_lines.append(nxt)
                if len(" ".join(answer_lines)) > 1200:
                    break
                j += 1
            answer = "\n".join(answer_lines).strip()
            if 120 <= len(answer) <= 1800:
                pairs.append({
                    "instruction": line,
                    "response": answer,
                    "topic": doc.topic,
                    "source_label": doc.source_label,
                    "source_url": doc.url,
                    "doc_id": doc.doc_id,
                    "risk_level": doc.risk_level,
                })
            i = j
        else:
            i += 1
        if len(pairs) >= max_pairs:
            break

    # fallback: one summary-style training example if nothing found
    if not pairs and len(doc.cleaned_text) >= 800:
        intro = doc.cleaned_text[:1200]
        pairs.append({
            "instruction": f"Tóm tắt ngắn gọn nội dung chính về {doc.title}.",
            "response": intro,
            "topic": doc.topic,
            "source_label": doc.source_label,
            "source_url": doc.url,
            "doc_id": doc.doc_id,
            "risk_level": doc.risk_level,
        })
    return pairs


def load_doc(path: Path) -> Doc:
    with open(path, "r", encoding="utf-8") as f:
        obj = json.load(f)
    title = str(obj.get("title", "")).strip()
    url = str(obj.get("url", "")).strip()
    crawled_at = str(obj.get("crawled_at", "")).strip()
    language = str(obj.get("language", "")).strip() or "unknown"
    raw_text = str(obj.get("text", ""))
    cleaned = clean_text(raw_text)
    domain = urlparse(url).netloc.lower().replace("www.", "")
    source_label = SAFE_DOMAIN_MAP.get(domain, domain or "unknown")
    topic = infer_topic(title, cleaned)
    audience = infer_audience(title, cleaned)
    risk_level = infer_risk_level(topic, cleaned)
    qscore, qreasons = quality_score(language, cleaned, domain, title)
    status = "keep"
    exclusion_reason = ""
    if qscore < 40:
        status = "exclude"
        exclusion_reason = qreasons or "low_quality"
    doc_id = sha1_text(f"{path.name}|{url}|{title}")
    return Doc(
        doc_id=doc_id,
        file_name=path.name,
        title=title,
        url=url,
        domain=domain,
        source_label=source_label,
        crawled_at=crawled_at,
        language=language,
        topic=topic,
        audience=audience,
        risk_level=risk_level,
        raw_text_len=len(raw_text),
        cleaned_text_len=len(cleaned),
        quality_score=qscore,
        status=status,
        exclusion_reason=exclusion_reason,
        cleaned_text=cleaned,
    )


def write_jsonl(path: Path, rows: Iterable[dict]) -> int:
    count = 0
    with open(path, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            count += 1
    return count


def main() -> int:
    args = parse_args()
    input_path = Path(args.input)
    output_dir = Path(args.output)
    temp_dir = output_dir / "_tmp"
    output_dir.mkdir(parents=True, exist_ok=True)
    temp_dir.mkdir(parents=True, exist_ok=True)

    json_files = list_json_files(input_path, temp_dir)
    docs: List[Doc] = [load_doc(p) for p in json_files]

    kept_docs = [d for d in docs if d.status == "keep" and d.cleaned_text_len >= args.min_clean_len]
    excluded_docs = [d for d in docs if d not in kept_docs]

    # Write manifest
    manifest_path = output_dir / "doc_manifest.csv"
    with open(manifest_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "doc_id", "file_name", "title", "url", "domain", "source_label", "crawled_at",
                "language", "topic", "audience", "risk_level", "raw_text_len", "cleaned_text_len",
                "quality_score", "status", "exclusion_reason"
            ],
        )
        writer.writeheader()
        for d in docs:
            row = asdict(d)
            row.pop("cleaned_text", None)
            writer.writerow(row)

    # RAG full documents
    rag_documents_rows = []
    for d in kept_docs:
        rag_documents_rows.append({
            "doc_id": d.doc_id,
            "title": d.title,
            "url": d.url,
            "domain": d.domain,
            "source_label": d.source_label,
            "crawled_at": d.crawled_at,
            "language": d.language,
            "topic": d.topic,
            "audience": d.audience,
            "risk_level": d.risk_level,
            "text": d.cleaned_text,
        })
    rag_documents_count = write_jsonl(output_dir / "rag_documents.jsonl", rag_documents_rows)

    # RAG chunks
    rag_chunk_rows = []
    for d in kept_docs:
        chunks = chunk_text(d.cleaned_text, args.chunk_size, args.chunk_overlap)
        for idx, chunk in enumerate(chunks, start=1):
            rag_chunk_rows.append({
                "chunk_id": f"{d.doc_id}_c{idx:03d}",
                "doc_id": d.doc_id,
                "chunk_index": idx,
                "title": d.title,
                "url": d.url,
                "domain": d.domain,
                "source_label": d.source_label,
                "topic": d.topic,
                "audience": d.audience,
                "risk_level": d.risk_level,
                "text": chunk,
                "text_len": len(chunk),
            })
    rag_chunks_count = write_jsonl(output_dir / "rag_chunks.jsonl", rag_chunk_rows)

    # Fine-tuning examples
    finetune_pairs = []
    for d in kept_docs:
        finetune_pairs.extend(extract_qa_pairs(d))

    # Deduplicate finetune pairs
    seen = set()
    dedup_pairs = []
    for p in finetune_pairs:
        key = (re.sub(r"\s+", " ", p["instruction"].strip().lower()), re.sub(r"\s+", " ", p["response"].strip().lower())[:400])
        if key in seen:
            continue
        seen.add(key)
        dedup_pairs.append(p)

    # Flat CSV pairs
    ft_csv = output_dir / "finetune_pairs.csv"
    with open(ft_csv, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["doc_id", "topic", "risk_level", "source_label", "source_url", "instruction", "response"],
        )
        writer.writeheader()
        for p in dedup_pairs:
            writer.writerow({
                "doc_id": p["doc_id"],
                "topic": p["topic"],
                "risk_level": p["risk_level"],
                "source_label": p["source_label"],
                "source_url": p["source_url"],
                "instruction": p["instruction"],
                "response": p["response"],
            })

    # Chat-format JSONL for fine-tuning
    ft_chat_rows = []
    system_prompt = (
        "Bạn là trợ lý tư vấn thông tin sức khỏe tâm thần và lối sống. "
        "Chỉ trả lời trong phạm vi nội dung nguồn đã được cung cấp. "
        "Không chẩn đoán, không thay thế chuyên gia y tế, không bịa thông tin. "
        "Nếu nội dung có yếu tố khủng hoảng hoặc tự làm hại, hãy ưu tiên khuyến nghị tìm hỗ trợ khẩn cấp phù hợp địa phương."
    )
    for p in dedup_pairs:
        ft_chat_rows.append({
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": p["instruction"]},
                {"role": "assistant", "content": p["response"]},
            ],
            "metadata": {
                "doc_id": p["doc_id"],
                "topic": p["topic"],
                "risk_level": p["risk_level"],
                "source_label": p["source_label"],
                "source_url": p["source_url"],
            },
        })
    finetune_chat_count = write_jsonl(output_dir / "finetune_chat.jsonl", ft_chat_rows)

    # Excluded docs
    excluded_count = write_jsonl(
        output_dir / "excluded_docs.jsonl",
        [
            {
                "doc_id": d.doc_id,
                "file_name": d.file_name,
                "title": d.title,
                "url": d.url,
                "domain": d.domain,
                "language": d.language,
                "quality_score": d.quality_score,
                "status": d.status,
                "exclusion_reason": d.exclusion_reason or ("below_min_clean_len" if d.cleaned_text_len < args.min_clean_len else "filtered"),
                "cleaned_text_preview": d.cleaned_text[:500],
            }
            for d in excluded_docs
        ],
    )

    topic_counts: Dict[str, int] = {}
    for d in kept_docs:
        topic_counts[d.topic] = topic_counts.get(d.topic, 0) + 1

    report = {
        "input_path": str(input_path),
        "json_files_found": len(json_files),
        "docs_kept": len(kept_docs),
        "docs_excluded": len(excluded_docs),
        "rag_documents": rag_documents_count,
        "rag_chunks": rag_chunks_count,
        "finetune_pairs": len(dedup_pairs),
        "finetune_chat": finetune_chat_count,
        "excluded_docs_written": excluded_count,
        "topic_counts_kept": topic_counts,
        "notes": [
            "Fine-tuning data is heuristic, derived from section questions/headings and following text.",
            "Review finetune_chat.jsonl manually before use in production fine-tuning.",
            "RAG outputs are safer to use directly after spot-checking chunk quality.",
            "Local crisis contacts for Vietnam/TDMU should be added separately before deployment.",
        ],
    }
    with open(output_dir / "processing_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
