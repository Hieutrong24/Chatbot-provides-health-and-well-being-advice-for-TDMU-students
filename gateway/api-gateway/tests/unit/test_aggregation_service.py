import pytest

from app.schemas.mood import MoodEntryCreate
from app.services.aggregation_service import aggregation_service
from app.services.gateway_mood_service import gateway_mood_service


@pytest.mark.asyncio
async def test_wellbeing_aggregation():
    subject_id = "anon:test"
    await gateway_mood_service.submit_entry(subject_id, MoodEntryCreate(score=8, emotion="happy", note="Ổn"))
    await gateway_mood_service.submit_entry(subject_id, MoodEntryCreate(score=6, emotion="tired", note="Hơi mệt"))

    result = await aggregation_service.get_wellbeing_insights(subject_id)
    assert result["subject_id"] == subject_id
    assert result["average_mood_score"] == 7.0
    assert len(result["resources"]) >= 1
