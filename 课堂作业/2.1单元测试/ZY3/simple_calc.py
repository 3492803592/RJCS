def check_age(age):
    """
    检查年龄是否合法
    合法年龄：0-150岁
    """
    if not isinstance(age, int):
        return "年龄必须是整数"
    
    if age < 0:
        return "年龄不能为负数"
    
    if age > 150:
        return "年龄不能超过150岁"
    
    return "年龄合法"

def calculate_level(score):
    """
    根据分数计算等级
    优秀：90-100，良好：75-89，及格：60-74，不及格：0-59
    """
    if not isinstance(score, int):
        return "分数必须是整数"
    
    if score < 0 or score > 100:
        return "分数必须在0-100之间"
    
    if score >= 90:
        return "优秀"
    elif score >= 75:
        return "良好"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"