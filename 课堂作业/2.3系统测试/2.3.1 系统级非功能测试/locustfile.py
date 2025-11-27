from locust import HttpUser, task, between
import random

class WebsiteUser(HttpUser):
    """
    模拟网站用户行为 - 负载测试
    """
    wait_time = between(1, 3)  # 用户思考时间1-3秒
    
    def on_start(self):
        """用户开始时执行"""
        self.user_id = f"test_user_{random.randint(1000, 9999)}"
    
    @task(5)  # 权重5，最频繁的操作
    def visit_homepage(self):
        """访问首页"""
        with self.client.get("/", name="01_首页", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"状态码: {response.status_code}")
    
    @task(4)  # 权重4
    def get_users_api(self):
        """调用用户API"""
        with self.client.get("/api/users", name="02_用户API", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"状态码: {response.status_code}")
    
    @task(3)  # 权重3
    def search_users(self):
        """搜索用户"""
        search_terms = ["user", "test", "admin", "john", "hello"]
        term = random.choice(search_terms)
        
        with self.client.get(f"/search?query={term}", name="03_搜索用户", catch_response=True) as response:
            if response.status_code == 200:
                # 检查响应中是否包含搜索词或用户数据
                if term in response.text or "username" in response.text:
                    response.success()
                else:
                    response.failure("搜索无结果")
            else:
                response.failure(f"状态码: {response.status_code}")
    
    @task(2)  # 权重2
    def add_new_user(self):
        """添加新用户"""
        username = f"loadtest_{random.randint(10000, 99999)}"
        email = f"{username}@test.com"
        
        with self.client.post("/add_user", 
                             data={"username": username, "email": email},
                             name="04_添加用户",
                             catch_response=True) as response:
            if response.status_code == 201:
                response.success()
            elif response.status_code == 400 and "用户名已存在" in response.text:
                response.success()  # 用户名冲突也算正常业务逻辑
            else:
                response.failure(f"状态码: {response.status_code}, 响应: {response.text}")
    
    @task(1)  # 权重1，较少执行
    def slow_endpoint(self):
        """访问慢接口"""
        with self.client.get("/slow", name="05_慢接口", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"状态码: {response.status_code}")