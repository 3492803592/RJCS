import requests
import time
import threading
import statistics

class ReliabilityTest:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def test_availability(self, duration=300, check_interval=10):
        """可用性测试 - 持续监测系统可用性"""
        print(f"=== 可用性测试 (持续{duration}秒) ===")
        
        start_time = time.time()
        checks = []
        errors = []
        
        while time.time() - start_time < duration:
            try:
                check_start = time.time()
                response = self.session.get(f"{self.base_url}/")
                response_time = time.time() - check_start
                
                status = "UP" if response.status_code == 200 else "DOWN"
                checks.append({
                    'timestamp': time.time(),
                    'status': status,
                    'response_time': response_time,
                    'status_code': response.status_code
                })
                
                if response.status_code != 200:
                    errors.append(f"时间 {time.ctime()}: 状态码 {response.status_code}")
                
                print(f"[{time.ctime()}] 状态: {status}, 响应时间: {response_time:.3f}s")
                
            except Exception as e:
                error_msg = f"时间 {time.ctime()}: 错误 {str(e)}"
                errors.append(error_msg)
                checks.append({
                    'timestamp': time.time(),
                    'status': 'ERROR',
                    'response_time': 0,
                    'error': str(e)
                })
                print(f"[{time.ctime()}] 状态: ERROR, 错误: {e}")
            
            time.sleep(check_interval)
        
        # 计算可用性指标
        total_checks = len(checks)
        successful_checks = len([c for c in checks if c['status'] == 'UP'])
        availability = (successful_checks / total_checks) * 100
        
        response_times = [c['response_time'] for c in checks if c['status'] == 'UP']
        
        return {
            'availability_percentage': availability,
            'total_checks': total_checks,
            'successful_checks': successful_checks,
            'failed_checks': total_checks - successful_checks,
            'avg_response_time': statistics.mean(response_times) if response_times else 0,
            'max_response_time': max(response_times) if response_times else 0,
            'min_response_time': min(response_times) if response_times else 0,
            'errors': errors
        }
    
    def test_stress_recovery(self):
        """压力恢复测试"""
        print("\n=== 压力恢复测试 ===")
        
        # 施加压力
        def apply_stress():
            for i in range(50):
                try:
                    requests.get(f"{self.base_url}/slow", timeout=10)
                except:
                    pass
        
        # 创建多个线程施加压力
        threads = []
        for i in range(10):
            thread = threading.Thread(target=apply_stress)
            threads.append(thread)
            thread.start()
        
        # 等待压力测试完成
        for thread in threads:
            thread.join()
        
        # 测试恢复能力
        time.sleep(5)  # 等待系统恢复
        
        recovery_checks = []
        for i in range(10):
            try:
                start_time = time.time()
                response = requests.get(f"{self.base_url}/")
                response_time = time.time() - start_time
                
                recovery_checks.append({
                    'success': response.status_code == 200,
                    'response_time': response_time
                })
                
                time.sleep(1)
            except Exception as e:
                recovery_checks.append({'success': False, 'error': str(e)})
        
        successful_recovery = len([c for c in recovery_checks if c.get('success', False)])
        recovery_rate = (successful_recovery / len(recovery_checks)) * 100
        
        return {
            'recovery_rate': recovery_rate,
            'recovery_checks': recovery_checks
        }
    
    def test_data_consistency(self):
        """数据一致性测试"""
        print("\n=== 数据一致性测试 ===")
        
        # 添加测试数据
        test_data = {
            "username": f"test_user_{int(time.time())}",
            "email": f"test_{int(time.time())}@example.com"
        }
        
        # 添加用户
        add_response = requests.post(f"{self.base_url}/add_user", data=test_data)
        
        if add_response.status_code == 201:
            # 验证数据一致性 - 搜索添加的用户
            search_response = requests.get(
                f"{self.base_url}/search", 
                params={"query": test_data["username"]}
            )
            
            data_consistent = test_data["username"] in search_response.text
            
            return {
                'data_consistency': data_consistent,
                'add_status': add_response.status_code,
                'search_found': test_data["username"] in search_response.text
            }
        else:
            return {
                'data_consistency': False,
                'add_status': add_response.status_code,
                'error': '添加用户失败'
            }

if __name__ == "__main__":
    tester = ReliabilityTest()
    
    # 执行可用性测试 (缩短测试时间用于演示)
    availability_result = tester.test_availability(duration=60, check_interval=5)
    
    # 执行压力恢复测试
    recovery_result = tester.test_stress_recovery()
    
    # 执行数据一致性测试
    consistency_result = tester.test_data_consistency()
    
    print("\n=== 可靠性测试总结 ===")
    print(f"可用性: {availability_result['availability_percentage']:.2f}%")
    print(f"平均响应时间: {availability_result['avg_response_time']:.3f}s")
    print(f"压力恢复率: {recovery_result['recovery_rate']:.2f}%")
    print(f"数据一致性: {consistency_result['data_consistency']}")