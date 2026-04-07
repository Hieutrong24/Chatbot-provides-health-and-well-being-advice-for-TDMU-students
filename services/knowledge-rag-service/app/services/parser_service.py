from app.utils.file_loader import load_text_content


class ParserService:
    def parse_text(self, content: str) -> str:
        return load_text_content(content)
