from locust import HttpUser , task, between
import random
import string

class PackageTrackingUser (HttpUser ):
    wait_time = between(0.01, 0.01)

    @task
    def track_package(self):
        tracking_id = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
        with self.client.get(f"/api/v1/track?tracking_id={tracking_id}", catch_response=True) as response:
            if response.status_code != 200:
                response.failure(f"Failed with status {response.status_code}")