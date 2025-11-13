from locust import HttpUser , task, between
import random

class EcommerceUser (HttpUser ):
    wait_time = between(1, 3)

    def on_start(self):
        # Start with a fresh session (cookies)
        self.client.cookies.clear()

    @task(3)
    def browse_products(self):
        self.client.get("/products")

    @task(5)
    def add_to_cart(self):
        # Randomly pick a product id between 1 and 5
        product_id = random.randint(1, 5)
        quantity = random.randint(1, 3)
        self.client.post("/cart/add", json={"product_id": product_id, "quantity": quantity})

    @task(2)
    def checkout(self):
        self.client.post("/checkout")
