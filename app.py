# app.py - 简单计算器应用

def add(a, b):
    """加法函数"""
    return a + b

def subtract(a, b):
    """减法函数"""
    return a - b

def multiply(a, b):
    """乘法函数"""
    return a * b

def divide(a, b):
    """除法函数"""
    if b == 0:
        raise ValueError("除数不能为0")
    return a / b

def power(a, b):
    """幂运算函数"""
    return a ** b

if __name__ == "__main__":
    print("=" * 40)
    print("简单计算器 - DevOps测试项目")
    print("=" * 40)
    print("2 + 3 =", add(2, 3))
    print("5 - 3 =", subtract(5, 3))
    print("4 * 3 =", multiply(4, 3))
    print("10 / 2 =", divide(10, 2))
    print("2 ^ 3 =", power(2, 3))
    print("=" * 40)
    print("所有计算完成！")

