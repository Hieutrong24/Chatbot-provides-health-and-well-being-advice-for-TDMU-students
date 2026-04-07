from app.schemas.llm import LLMMessage, LLMResponse
from app.utils.token_counter import estimate_tokens


class LLMClient:
    def generate(self, messages: list[LLMMessage], risk_level: str, citations: list[dict]) -> LLMResponse:
        user_input = messages[-1].content if messages else ""
        citation_text = ""
        if citations:
            titles = ", ".join(item.get("title", "Nguồn") for item in citations[:2])
            citation_text = f" Thông tin tham khảo: {titles}."
        if risk_level in {"high", "critical"}:
            answer = "Mình ghi nhận đây là tình huống có mức độ rủi ro cao. Bạn cần tìm người hỗ trợ trực tiếp ngay bây giờ và liên hệ dịch vụ khẩn cấp hoặc chuyên gia tư vấn gần nhất." + citation_text
        else:
            answer = f"Mình đã tiếp nhận chia sẻ của bạn. Gợi ý hiện tại là chia nhỏ vấn đề, nghỉ ngắn, hít thở chậm và tìm người đáng tin cậy để trao đổi nếu cần.{citation_text}"
        return LLMResponse(answer=answer, usage_tokens=estimate_tokens(user_input + answer))
