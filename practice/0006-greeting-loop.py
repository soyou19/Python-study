# 第 06 课：可跳过、可退出的重复问候
# 运行方式：python practice/0006-greeting-loop.py
# 试试依次输入：小明、skip、小红、quit

while True:
    print('请输入名字（输入 skip 跳过，输入 quit 结束）：')
    name = input()

    if name == 'skip':
        continue
    if name == 'quit':
        break

    print('你好，' + name)

print('再见！')
