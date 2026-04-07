class ResponsePostprocessor:
    def clean(self, text: str) -> str:
        return " ".join(text.strip().split())

    def actions_from_risk(self, risk_level: str) -> list[str]:
        if risk_level in {"high", "critical"}:
            return [
                "Liên hệ chuyên gia tư vấn hoặc người hỗ trợ tin cậy ngay lập tức",
                "Nếu có nguy cơ khẩn cấp, gọi dịch vụ cấp cứu hoặc đường dây nóng phù hợp",
            ]
        if risk_level == "medium":
            return ["Khuyến nghị theo dõi cảm xúc và liên hệ hỗ trợ tâm lý khi cần"]
        return ["Tiếp tục theo dõi sức khỏe tinh thần và duy trì thói quen lành mạnh"]
