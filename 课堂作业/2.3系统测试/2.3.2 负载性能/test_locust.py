from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
    # 每个用户的请求间隔时间（秒）
    wait_time = between(1, 3)

    @task
    def order_book(self):
        self.client.post("/order", json={"item": "book", "qty": 1})
