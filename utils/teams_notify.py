# Minimal MS Teams webhook notifier
import requests
import json

class TeamsNotifier:
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url

    def send_simple_message(self, text: str):
        if not self.webhook_url:
            return
        payload = {"text": text}
        try:
            requests.post(self.webhook_url, json=payload, timeout=5)
        except Exception as e:
            print("Failed to send teams message:", e)
