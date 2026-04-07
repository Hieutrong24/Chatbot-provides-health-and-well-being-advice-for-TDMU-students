from pathlib import Path

from app.schemas.llm import LLMMessage

BASE_DIR = Path(__file__).resolve().parents[3]
PROMPT_DIR = BASE_DIR / "shared-prompts"

DEFAULT_SYSTEM_PROMPT = "Bạn là chatbot hỗ trợ sức khỏe tinh thần cho sinh viên TDMU. Trả lời an toàn, ngắn gọn, hỗ trợ và không chẩn đoán thay chuyên gia."


class PromptService:
    def build_messages(self, history: list[LLMMessage], user_message: str) -> list[LLMMessage]:
        return [LLMMessage(role="system", content=DEFAULT_SYSTEM_PROMPT), *history, LLMMessage(role="user", content=user_message)]
