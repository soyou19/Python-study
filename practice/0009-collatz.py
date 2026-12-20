# 第 09 课选做挑战：Collatz 序列（教材 §3.11.1–3.11.2）
# 运行方式：python practice/0009-collatz.py
# 输入一个正整数，程序会不断计算，直到得到 1。

def collatz(number):
    if number % 2 == 0:
        result = number // 2
    else:
        result = 3 * number + 1
    print(result)
    return result

while True:
    text = input('请输入一个正整数：')
    try:
        number = int(text)
    except ValueError:
        print('要输入整数，比如 3。')
        continue
    if number <= 0:
        print('请输入大于 0 的正整数。')
        continue
    break

while number != 1:
    number = collatz(number)
print('到 1 了！')
