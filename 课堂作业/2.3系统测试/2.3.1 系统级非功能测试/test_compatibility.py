from selenium import webdriver
import time

def simple_compatibility_test():
    """最简单的兼容性测试"""
    print("开始兼容性测试...")
    
    # 只测试Chrome
    try:
        driver = webdriver.Chrome()
        driver.get("http://localhost:5000")
        time.sleep(2)
        
        # 检查1: 页面是否加载
        if "用户管理" in driver.page_source:
            print("✅ 页面加载成功")
        else:
            print("❌ 页面加载失败")
        
        # 检查2: 是否有表单
        if "username" in driver.page_source and "email" in driver.page_source:
            print("✅ 表单元素正常")
        else:
            print("❌ 表单元素缺失")
            
        driver.quit()
        print("🎉 兼容性测试完成")
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")

if __name__ == "__main__":
    simple_compatibility_test()