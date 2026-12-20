# 第 09 课升级版：接住乱输入 + 再来一局
# 运行方式：python practice/0009-guess-number-robust.py
# 输入非整数的内容不会扣次数；一局结束后可以输入 y 再玩。

import random

def play_game():
    secret_number = random.randint(1, 20)
    print('我想好了一个 1 到 20 之间的整数。')
    guesses_taken = 0

    while guesses_taken < 6:
        print('请猜一个数（还剩 ' + str(6 - guesses_taken) + ' 次机会）：')
        try:
            guess = int(input())
        except ValueError:
            print('要输入整数，比如 10。这次不算。')
            continue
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

while True:
    play_game()
    again = input('再玩一局吗？输入 y 继续，其他键结束：')
    if again != 'y':
        break
print('谢谢你玩，再见！')
