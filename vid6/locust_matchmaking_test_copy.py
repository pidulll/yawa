from locust import HttpUser , task, between
import threading

class MatchmakingUser (HttpUser ):
    wait_time = between(0.1, 1)
    _lock = threading.Lock()
    _counter = 0

    def on_start(self):
        with self._lock:
            MatchmakingUser ._counter += 1
            user_number = MatchmakingUser ._counter

        player_name = f"player_{user_number}"
        response = self.client.post("/login", json={"player_name": player_name})
        if response.status_code == 200 and response.json().get("success"):
            self.player_id = response.json()["player_id"]
        else:
            self.player_id = None

    @task(3)
    def request_match(self):
        if not self.player_id:
            return
        response = self.client.post("/match/request", json={"player_id": self.player_id})
        if response.status_code == 200:
            msg = response.json().get("message", "")
            if "lobby created" in msg.lower():
                print(f"{self.player_id} assigned to lobby")

    @task(1)
    def get_lobby_info(self):
        pass