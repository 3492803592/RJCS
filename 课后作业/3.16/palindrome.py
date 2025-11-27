def is_palindrome(s: str) -> bool:
    """判断字符串是否为回文"""
    s = s.lower().replace(" ", "")
    return s == s[::-1]
