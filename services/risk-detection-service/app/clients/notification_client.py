class NotificationClient:
    def send(self, channel: str, payload: dict) -> dict:
        return {"channel": channel, "delivered": True, "payload": payload}
