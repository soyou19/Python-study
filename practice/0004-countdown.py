# 第 04 课：倒计时器
# 运行方式：python practice/0004-countdown.py
# 试一试：输入 3、1、0，观察 while 的进入和退出。

print('从几开始倒计时？')
count = int(input())

while count > 0:
    print(count)
    count = count - 1

print('发射！')
