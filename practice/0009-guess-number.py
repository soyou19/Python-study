# 第 09 课：猜数字游戏（教材 §3.8）
# 运行方式：python practice/0009-guess-number.py
# 电脑从 1 到 20 里随机想一个整数，你最多猜 6 次。

import random

def play_game():
    secret_number = random.randint(1, 20)
    print('我想好了一个 1 到 20 之间的整数。')
    guesses_taken = 0

    while guesses_taken < 6:
        print('请猜一个数（还剩 ' + str(6 - guesses_taken) + ' 次机会）：')
        guess = int(input())
        guesses_taken = guesses_taken + 1

        if guess < secret_number:
            print('太小了。')
        elif guess > secret_number:
            print('太大了。')
        else:
            break

    if guess == secret_number:
        print('猜对了！你用了 ' + str(guesses_taken) + ' 次。')
    else:
        print('很遗憾，答案是 ' + str(secret_number) + '。')

play_game()
