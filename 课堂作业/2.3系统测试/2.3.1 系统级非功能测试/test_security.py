import requests
import json

class SecurityTest:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
    
    def test_sql_injection(self):
        """SQL注入测试"""
        print("=== SQL注入测试 ===")
        
        # 测试正常输入
        normal_payload = "user1"
        response = requests.get(f"{self.base_url}/search", params={"query": normal_payload})
        print(f"正常输入测试: 状态码={response.status_code}")
        
        # SQL注入payloads
        sql_payloads = [
            "' OR '1'='1",
            "' UNION SELECT 1,2,3--",
            "'; DROP TABLE users--",
            "' OR 1=1--"
        ]
        
        vulnerabilities = []
        for payload in sql_payloads:
            try:
                response = requests.get(f"{self.base_url}/search", params={"query": payload})
                
                # 检测漏洞迹象
                if "error" in response.text.lower() or response.status_code == 500:
                    vulnerabilities.append(f"可能的SQL注入漏洞: {payload}")
                    print(f"⚠️  发现漏洞: {payload}")
                else:
                    print(f"✓ 安全: {payload}")
                    
            except Exception as e:
                print(f"测试失败: {payload}, 错误: {e}")
        
        return vulnerabilities
    
    def test_xss_vulnerability(self):
        """XSS漏洞测试"""
        print("\n=== XSS漏洞测试 ===")
        
        xss_payloads = [
            "<script>alert('XSS')</script>",
            "<img src=x onerror=alert('XSS')>",
            "<body onload=alert('XSS')>"
        ]
        
        xss_vulnerabilities = []
        for payload in xss_payloads:
            # 测试搜索功能
            response = requests.get(f"{self.base_url}/search", params={"query": payload})
            
            if payload in response.text:
                xss_vulnerabilities.append(f"可能的XSS漏洞: {payload}")
                print(f"⚠️  发现XSS漏洞: {payload}")
            else:
                print(f"✓ XSS安全: {payload}")
        
        return xss_vulnerabilities
    
    def test_input_validation(self):
        """输入验证测试"""
        print("\n=== 输入验证测试 ===")
        
        # 测试空输入
        response = requests.post(f"{self.base_url}/add_user", data={})
        if response.status_code != 400:
            print("⚠️  输入验证不足: 空输入未被正确拒绝")
        
        # 测试恶意输入
        malicious_inputs = [
            {"username": "admin'--", "email": "test@test.com"},
            {"username": "a"*1000, "email": "test@test.com"}  # 超长用户名
        ]
        
        for data in malicious_inputs:
            response = requests.post(f"{self.base_url}/add_user", data=data)
            if response.status_code == 201:
                print(f"⚠️  输入验证不足: {data}")

if __name__ == "__main__":
    tester = SecurityTest()
    
    # 执行安全测试
    sql_vulns = tester.test_sql_injection()
    xss_vulns = tester.test_xss_vulnerability()
    tester.test_input_validation()
    
    print("\n=== 安全测试总结 ===")
    print(f"SQL注入漏洞: {len(sql_vulns)}个")
    print(f"XSS漏洞: {len(xss_vulns)}个")