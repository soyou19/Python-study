# 第 09 课补充：猜中时用 sys.exit() 结束整个程序
# 运行方式：python practice/0009-guess-number-sysexit.py
# 这一版没有 break：猜中后打印祝贺并立刻结束。

import random
import sys

secret_number = random.randint(1, 20)
print('我想好了一个 1 到 20 之间的整数。')

guesses_taken = 0
while guesses_taken < 6:
    guesses_taken = guesses_taken + 1
    guess = int(input('请猜一个数（还剩 ' + str(7 - guesses_taken) + ' 次机会）：'))
    if guess < secret_number:
        print('太小了。')
    elif guess > secret_number:
        print('太大了。')
    else:
        print('猜对了！你用了 ' + str(guesses_taken) + ' 次。')
        sys.exit()
print('很遗憾，答案是 ' + str(secret_number) + '。')
