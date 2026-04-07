from __future__ import annotations

from app.services.gateway_knowledge_service import gateway_knowledge_service
from app.services.gateway_mood_service import gateway_mood_service
from app.services.gateway_risk_service import gateway_risk_service


class AggregationService:
    async def get_wellbeing_insights(self, subject_id: str) -> dict:
        mood_summary = await gateway_mood_service.wellbeing_summary(subject_id)
        generic_query = "quản lý căng thẳng sinh viên" if mood_summary["score"] < 70 else "duy trì sức khỏe tinh thần"
        articles = await gateway_knowledge_service.list_articles(query=generic_query)
        risk = await gateway_risk_service.analyze(
            text=f"wellbeing_score={mood_summary['score']} label={mood_summary['label']}",
            session_id=f"wellbeing:{subject_id}",
        )

        score = float(mood_summary.get("score", 0.0) or 0.0)
        if score >= 70:
            status = "stable"
            trend = "positive"
            recommendations = [
                "Duy trì lịch ngủ và nghỉ ngắn giữa các ca học tập.",
                "Tiếp tục theo dõi cảm xúc để phát hiện biến động sớm.",
            ]
        elif score >= 40:
            status = "monitor"
            trend = "mixed"
            recommendations = [
                "Giảm tải khối lượng việc trong 1-2 ngày tới nếu có thể.",
                "Ưu tiên bài tập thở hoặc đi bộ ngắn để ổn định nhịp sinh hoạt.",
            ]
        else:
            status = "needs-support"
            trend = "downward"
            recommendations = [
                "Liên hệ người hỗ trợ tin cậy hoặc cố vấn tâm lý trong hôm nay.",
                "Tránh ở một mình quá lâu nếu đang cảm thấy quá tải.",
            ]

        return {
            "subject_id": subject_id,
            "wellbeing_score": score,
            "wellbeing_label": mood_summary.get("label", "unknown"),
            "wellbeing_status": status,
            "mood_trend": trend,
            "recommendations": recommendations,
            "resources": articles[:3],
            "risk_level": risk["level"],
            "generated_at": mood_summary.get("generated_at"),
        }


aggregation_service = AggregationService()
