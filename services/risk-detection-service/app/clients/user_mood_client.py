class UserMoodClient:
    def get_recent_mood(self, session_id: str) -> dict:
        return {"session_id": session_id, "mood": "unknown"}
