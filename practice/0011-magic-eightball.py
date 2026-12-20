# 第 11 课 · 神奇 8 球（列表版）
# 运行：python 0011-magic-eightball.py
import random

messages = [
    '会实现的',
    '再等一等',
    '现在还不能确定',
    '别抱太大希望',
]

index = random.randint(0, len(messages) - 1)
print(messages[index])
