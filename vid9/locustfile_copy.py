from locust import HttpUser , task, between
import random
import string

class PackageTrackingUser (HttpUser ):
    wait_time = between(0.01, 0.02)  # 10-20 ms wait time to control request rate

    @task
    def track_package(self):
        # Generate a random tracking ID (10 alphanumeric chars)
        tracking_id = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
        with self.client.get(f"/api/v1/track?tracking_id={tracking_id}", catch_response=True) as response:
            if response.status_code != 200:
                response.failure(f"Failed with status {response.status_code}")
