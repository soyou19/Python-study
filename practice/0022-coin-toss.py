"""第 22 课 · 修好后的硬币抛掷游戏（教材 §10.8）

运行：python 0022-coin-toss.py
输入 heads 或 tails 来猜，你有两次机会。
"""

import random

guess = ''
while guess not in ('heads', 'tails'):
    print('Guess the coin toss! Enter heads or tails:')
    guess = input()

toss = random.randint(0, 1)                  # 0 is tails, 1 is heads
toss = 'heads' if toss == 1 else 'tails'    # 修复 1：把 0/1 翻成字符串

if toss == guess:
    print('You got it!')
else:
    print('Nope! Guess again!')
    guess = input()                         # 修复 2：原书写成 guesss，比较的还是旧值
    if toss == guess:
        print('You got it!')
    else:
        print('Nope. You are really bad at this game.')
