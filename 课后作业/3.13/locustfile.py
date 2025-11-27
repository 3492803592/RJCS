from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def register(self):
        self.client.post("/register", json={
            "username": "user_" + str(self.environment.runner.user_count),
            "password": "123456"
        })

    @task
    def login(self):
        self.client.post("/login", json={
            "username": "user_1",
            "password": "123456"
        })
