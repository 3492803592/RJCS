from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import os
import time
import json

class MultiBrowserLoginTest:
    def __init__(self, browser_name='chrome'):
        self.browser_name = browser_name.lower()
        self.driver = None
        self.test_results = []
        self.setup_driver()
    
    def setup_driver(self):
        """设置浏览器驱动"""
        try:
            print(f"🚀 启动 {self.browser_name.upper()} 浏览器...")
            
            # 获取文件路径
            current_dir = os.path.dirname(os.path.abspath(__file__))
            login_file = os.path.join(current_dir, 'login.html')
            self.file_url = f"file:///{login_file.replace(os.sep, '/')}"
            
            if self.browser_name == 'chrome':
                # Chrome 配置
                service = ChromeService(ChromeDriverManager().install())
                options = webdriver.ChromeOptions()
                options.add_argument('--no-sandbox')
                options.add_argument('--disable-dev-shm-usage')
                options.add_argument('--window-size=1920,1080')
                self.driver = webdriver.Chrome(service=service, options=options)
                
            elif self.browser_name == 'edge':
                # Edge 配置
                service = EdgeService(EdgeChromiumDriverManager().install())
                options = webdriver.EdgeOptions()
                options.add_argument('--no-sandbox')
                options.add_argument('--disable-dev-shm-usage')
                options.add_argument('--window-size=1920,1080')
                self.driver = webdriver.Edge(service=service, options=options)
            
            print(f"✅ {self.browser_name.upper()} 浏览器启动成功")
            
            # 访问页面
            self.driver.get(self.file_url)
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            
        except Exception as e:
            print(f"❌ {self.browser_name.upper()} 浏览器启动失败: {e}")
            raise
    
    def take_screenshot(self, test_name):
        """截图保存"""
        screenshot_dir = "screenshots"
        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)
        
        filename = f"{screenshot_dir}/{self.browser_name}_{test_name}_{int(time.time())}.png"
        self.driver.save_screenshot(filename)
        return filename
    
    def test_page_load(self):
        """测试页面加载"""
        test_name = "页面加载测试"
        print(f"\n📄 执行 {test_name}...")
        
        try:
            # 检查页面标题
            title = self.driver.title
            assert "用户登录" in title, f"页面标题不正确: {title}"
            
            # 检查关键元素
            elements_to_check = [
                ("username", "用户名输入框"),
                ("password", "密码输入框"),
                ("loginForm", "登录表单"),
                ("btn", "登录按钮")
            ]
            
            for element_id, description in elements_to_check:
                element = self.driver.find_element(By.ID, element_id) if element_id != "btn" else self.driver.find_element(By.CLASS_NAME, element_id)
                assert element.is_displayed(), f"{description}未显示"
                assert element.is_enabled(), f"{description}未启用"
            
            # 检查浏览器检测功能
            browser_info = self.driver.find_element(By.ID, "browserInfo")
            assert "浏览器" in browser_info.text, "浏览器检测功能异常"
            
            screenshot = self.take_screenshot("page_load")
            
            self.test_results.append({
                "test": test_name,
                "status": "PASS",
                "screenshot": screenshot,
                "browser": self.browser_name
            })
            print(f"✅ {test_name} - 通过")
            return True
            
        except Exception as e:
            self.test_results.append({
                "test": test_name,
                "status": "FAIL",
                "error": str(e),
                "browser": self.browser_name
            })
            print(f"❌ {test_name} - 失败: {e}")
            return False
    
    def test_successful_login(self, username="admin", password="123456"):
        """测试成功登录"""
        test_name = f"成功登录测试({username})"
        print(f"\n🔐 执行 {test_name}...")
        
        try:
            # 定位元素
            username_input = self.driver.find_element(By.ID, "username")
            password_input = self.driver.find_element(By.ID, "password")
            login_btn = self.driver.find_element(By.CLASS_NAME, "btn")
            
            # 清空并输入
            username_input.clear()
            username_input.send_keys(username)
            password_input.clear()
            password_input.send_keys(password)
            
            # 点击登录
            login_btn.click()
            
            # 等待结果
            WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located((By.ID, "message"))
            )
            
            # 验证成功消息
            message = self.driver.find_element(By.ID, "message")
            assert "登录成功" in message.text, "成功登录消息未显示"
            assert "success" in message.get_attribute("class"), "成功样式未应用"
            
            screenshot = self.take_screenshot(f"success_login_{username}")
            
            self.test_results.append({
                "test": test_name,
                "status": "PASS", 
                "screenshot": screenshot,
                "browser": self.browser_name,
                "credentials": f"{username}/{password}"
            })
            print(f"✅ {test_name} - 通过")
            return True
            
        except Exception as e:
            self.test_results.append({
                "test": test_name,
                "status": "FAIL",
                "error": str(e),
                "browser": self.browser_name,
                "credentials": f"{username}/{password}"
            })
            print(f"❌ {test_name} - 失败: {e}")
            return False
    
    def test_failed_login(self, username="wrong", password="wrong"):
        """测试失败登录"""
        test_name = "失败登录测试"
        print(f"\n🚫 执行 {test_name}...")
        
        try:
            # 刷新页面重新开始
            self.driver.refresh()
            WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            
            # 输入错误凭据
            username_input = self.driver.find_element(By.ID, "username")
            password_input = self.driver.find_element(By.ID, "password")
            login_btn = self.driver.find_element(By.CLASS_NAME, "btn")
            
            username_input.clear()
            username_input.send_keys(username)
            password_input.clear()
            password_input.send_keys(password)
            
            # 点击登录
            login_btn.click()
            
            # 等待错误消息
            WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located((By.ID, "message"))
            )
            
            # 验证错误消息
            message = self.driver.find_element(By.ID, "message")
            assert "登录失败" in message.text, "错误登录消息未显示"
            assert "error" in message.get_attribute("class"), "错误样式未应用"
            
            screenshot = self.take_screenshot("failed_login")
            
            self.test_results.append({
                "test": test_name,
                "status": "PASS",
                "screenshot": screenshot, 
                "browser": self.browser_name
            })
            print(f"✅ {test_name} - 通过")
            return True
            
        except Exception as e:
            self.test_results.append({
                "test": test_name,
                "status": "FAIL",
                "error": str(e),
                "browser": self.browser_name
            })
            print(f"❌ {test_name} - 失败: {e}")
            return False
    
    def test_form_validation(self):
        """测试表单验证"""
        test_name = "表单验证测试"
        print(f"\n📝 执行 {test_name}...")
        
        try:
            # 刷新页面
            self.driver.refresh()
            WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            
            # 尝试空表单提交
            login_btn = self.driver.find_element(By.CLASS_NAME, "btn")
            login_btn.click()
            
            # 检查HTML5验证是否工作
            username_input = self.driver.find_element(By.ID, "username")
            is_required = username_input.get_attribute("required")
            
            assert is_required is not None, "用户名字段未设置必填验证"
            
            screenshot = self.take_screenshot("form_validation")
            
            self.test_results.append({
                "test": test_name,
                "status": "PASS",
                "screenshot": screenshot,
                "browser": self.browser_name
            })
            print(f"✅ {test_name} - 通过")
            return True
            
        except Exception as e:
            self.test_results.append({
                "test": test_name,
                "status": "FAIL", 
                "error": str(e),
                "browser": self.browser_name
            })
            print(f"❌ {test_name} - 失败: {e}")
            return False
    
    def run_all_tests(self):
        """运行所有测试"""
        print(f"\n{'='*60}")
        print(f"🎯 在 {self.browser_name.upper()} 中执行完整测试套件")
        print(f"{'='*60}")
        
        tests = [
            self.test_page_load,
            lambda: self.test_successful_login("admin", "123456"),
            lambda: self.test_successful_login("user", "123456"), 
            self.test_failed_login,
            self.test_form_validation
        ]
        
        for test in tests:
            test()
            time.sleep(1)  # 测试间间隔
        
        return self.test_results
    
    def close(self):
        """关闭浏览器"""
        if self.driver:
            self.driver.quit()
            print(f"🔚 已关闭 {self.browser_name.upper()} 浏览器")

def generate_report(test_results):
    """生成测试报告"""
    report = {
        "summary": {
            "total_tests": len(test_results),
            "passed": len([r for r in test_results if r["status"] == "PASS"]),
            "failed": len([r for r in test_results if r["status"] == "FAIL"]),
            "browsers": list(set([r["browser"] for r in test_results]))
        },
        "details": test_results
    }
    
    # 保存JSON报告
    with open("test_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    
    return report

def main():
    """主函数"""
    browsers = ['chrome', 'edge']
    all_results = []
    
    for browser in browsers:
        tester = None
        try:
            tester = MultiBrowserLoginTest(browser)
            results = tester.run_all_tests()
            all_results.extend(results)
            time.sleep(2)  # 浏览器间间隔
            
        except Exception as e:
            print(f"❌ 无法测试 {browser}: {e}")
            
        finally:
            if tester:
                tester.close()
    
    # 生成报告
    print(f"\n{'='*80}")
    print("📊 多浏览器测试最终报告")
    print(f"{'='*80}")
    
    report = generate_report(all_results)
    
    # 打印摘要
    summary = report["summary"]
    print(f"总测试数: {summary['total_tests']}")
    print(f"通过: {summary['passed']} ✅")
    print(f"失败: {summary['failed']} ❌")
    print(f"测试浏览器: {', '.join(summary['browsers'])}")
    
    # 按浏览器分组显示结果
    for browser in summary['browsers']:
        browser_tests = [r for r in all_results if r['browser'] == browser]
        passed = len([r for r in browser_tests if r['status'] == 'PASS'])
        total = len(browser_tests)
        print(f"\n{browser.upper():<10}: {passed}/{total} 通过 ({passed/total*100:.1f}%)")
    
    print(f"\n📄 详细报告已保存至: test_report.json")
    print(f"🖼️  截图已保存至: screenshots/ 目录")

if __name__ == "__main__":
    main()