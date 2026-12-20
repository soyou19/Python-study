# 第 08 课：函数的边界 —— 作用域、None 与异常
# 运行方式：python practice/0008-scope-none-exceptions.py
# 这是一个把本课概念放在一起的演示；每一段前都写了它在示范什么。

# 1) 局部变量只活在函数里。
def local_demo():
    inside = '我在函数里'
    print(inside)

local_demo()
# print(inside)   # ← 去掉这一行开头的 # 再运行，会看到 NameError：inside 在函数外不存在。


# 2) 用 global 声明后，函数才能修改外面的变量。
level = '普通'

def level_up():
    global level
    level = '提高'

level_up()
print(level)          # 提高


# 3) 没有 return 的函数，调用结果是 None；print() 自己也返回 None。
def no_return():
    print('这一行来自 no_return()')

value = no_return()
print(value)          # None


# 4) print 的关键字参数：sep 管分隔，end 管结尾。
print('2026', '12', '20', sep='-')
print('同一行', end='')
print('接着写')


# 5) try / except 接住 ZeroDivisionError 和 ValueError。
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print('除数不能是 0。')
        return None

print(safe_divide(10, 2))
print(safe_divide(10, 0))

try:
    int('abc')
except ValueError:
    print('abc 不是整数，int() 会触发 ValueError。')
