# 第 12 课 · 字典：用键找到值
# 数出 message 中每个字符出现的次数，再用 pprint 排版显示。

import pprint

message = 'It was a bright cold day in April, and the clocks were striking thirteen.'
count = {}

for character in message:
    count.setdefault(character, 0)
    count[character] = count[character] + 1

pprint.pprint(count)

# 试一试：把 message 改成 'Mississippi'，先预测再运行。
# 想验证某个字符的次数，可以在末尾加一行：print(count['s'])
