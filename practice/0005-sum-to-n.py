# 第 05 课：1 到 n 的求和器
# 运行方式：python practice/0005-sum-to-n.py
# 试一试：输入 1、5、0、100，观察 range 与累加器的配合。

print('从 1 加到几？')
limit = int(input())
total = 0

for number in range(1, limit + 1):
    total = total + number

print(total)
