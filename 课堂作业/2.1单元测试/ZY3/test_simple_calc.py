import unittest
import simple_calc

class TestSimpleCalc(unittest.TestCase):

    def test_check_age(self):
        """测试年龄检查函数"""
        # 边界值测试
        self.assertEqual(simple_calc.check_age(-1), "年龄不能为负数")
        self.assertEqual(simple_calc.check_age(0), "年龄合法")
        self.assertEqual(simple_calc.check_age(1), "年龄合法")
        self.assertEqual(simple_calc.check_age(149), "年龄合法")
        self.assertEqual(simple_calc.check_age(150), "年龄合法")
        self.assertEqual(simple_calc.check_age(151), "年龄不能超过150岁")
        
        # 等价类测试
        self.assertEqual(simple_calc.check_age(50), "年龄合法")
        self.assertEqual(simple_calc.check_age("20"), "年龄必须是整数")

    def test_calculate_level(self):
        """测试分数等级计算函数"""
        # 边界值测试
        self.assertEqual(simple_calc.calculate_level(-1), "分数必须在0-100之间")
        self.assertEqual(simple_calc.calculate_level(0), "不及格")
        self.assertEqual(simple_calc.calculate_level(59), "不及格")
        self.assertEqual(simple_calc.calculate_level(60), "及格")
        self.assertEqual(simple_calc.calculate_level(74), "及格")
        self.assertEqual(simple_calc.calculate_level(75), "良好")
        self.assertEqual(simple_calc.calculate_level(89), "良好")
        self.assertEqual(simple_calc.calculate_level(90), "优秀")
        self.assertEqual(simple_calc.calculate_level(100), "优秀")
        self.assertEqual(simple_calc.calculate_level(101), "分数必须在0-100之间")
        
        # 等价类测试
        self.assertEqual(simple_calc.calculate_level(30), "不及格")
        self.assertEqual(simple_calc.calculate_level(65), "及格")
        self.assertEqual(simple_calc.calculate_level(80), "良好")
        self.assertEqual(simple_calc.calculate_level(95), "优秀")
        self.assertEqual(simple_calc.calculate_level("90"), "分数必须是整数")

if __name__ == '__main__':
    unittest.main()