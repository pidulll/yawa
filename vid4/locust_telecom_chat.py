from locust import HttpUser , task, between
import random
import time
import json

class TelecomChatUser (HttpUser ):
    wait_time = between(0.5, 2)  # Simulate user think time between requests

    def on_start(self):
        # Each user gets a unique chat_id (simulate different chat sessions)
        self.chat_id = f"chat_{random.randint(1, 1000)}"
        self.user_name = f"user_{random.randint(1, 2000)}"

    @task(3)
    def send_message(self):
        message_texts = [
            "Hello, I need help with my bill.",
            "My internet is down, can you assist?",
            "How do I upgrade my plan?",
            "I want to report a service outage.",
            "Thank you for your help!",
            "Can you explain my last invoice?",
            "Is there a promotion available?",
            "I want to change my address.",
            "My phone is not working properly.",
            "Please connect me to a technician."
        ]
        message = random.choice(message_texts)
        payload = {
            "user": self.user_name,
            "message": message
        }
        self.client.post(f"/chat/{self.chat_id}/messages", json=payload)

    @task(2)
    def get_messages(self):
        self.client.get(f"/chat/{self.chat_id}/messages")

