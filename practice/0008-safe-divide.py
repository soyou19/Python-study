# 第 08 课小项目：安全除法器
# 运行方式：python practice/0008-safe-divide.py

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print('除数不能是 0。')
        return None

print(safe_divide(12, 3))
result = safe_divide(12, 0)
print(result)
print(safe_divide(12, 4))
