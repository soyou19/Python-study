"""第 33 课 · 短信通知离线演练

不用 Twilio 账号、不联网，也不会真的发送短信。
"""

import random

outbox = []

def textmyself(message):
    """模拟 textMyself.textmyself()：把消息记进 outbox，并打印出来。"""
    outbox.append(message)
    print("【模拟短信】" + message)

# 一、随机分配家务：抽一件，马上删掉，避免一件家务分给两个人。
chores = ["洗碗", "拖地", "倒垃圾", "遛狗"]
people = ["小明", "小红", "小刚"]

rng = random.Random(33)     # 固定随机种子，方便核对输出；平时可以去掉 33
remaining = chores.copy()
for person in people:
    job = rng.choice(remaining)
    remaining.remove(job)
    textmyself(person + "，本周你负责：" + job)

# 二、带伞提醒：只有会下雨时才通知。
rain_forecast = True
if rain_forecast:
    textmyself("今天会下雨，出门记得带伞。")

print("模拟发件箱共有 " + str(len(outbox)) + " 条消息。")
