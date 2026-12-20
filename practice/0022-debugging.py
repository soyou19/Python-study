"""第 22 课 · 调试工具箱演示

运行：python 0022-debugging.py
依次演示 raise、traceback.format_exc()、assert 和 logging。
"""

import logging
import traceback


# 1) raise：函数发现问题时主动抛出异常，由调用者决定怎么处理。
def split_bill(total, people):
    if people <= 0:
        raise Exception('人数必须大于 0')
    return total / people


for n in (4, 0, 2):
    try:
        print('每人应付：' + str(split_bill(120, n)) + ' 元')
    except Exception as err:
        print('没能计算：' + str(err))


# 2) traceback.format_exc()：把完整的反向跟踪收成字符串，程序继续运行。
try:
    1 / 0
except ZeroDivisionError:
    details = traceback.format_exc()
    print('已收好出错线索，程序继续。')
    print('最后一行：' + details.strip().splitlines()[-1])


# 3) assert：检查「此刻必须成立」的程序员假设。
score = 85
assert 0 <= score <= 100, '分数越界：' + str(score)
print('分数有效：' + str(score))


# 4) logging：用级别留下过程线索，找 bug 时再把级别调低。
logging.basicConfig(level=logging.DEBUG,
                    format='%(levelname)s - %(message)s')


def factorial(n):
    logging.debug('开始计算 ' + str(n) + ' 的阶乘')
    total = 1
    for i in range(1, n + 1):
        total *= i
        logging.debug('i is ' + str(i) + ', total is ' + str(total))
    return total


print(factorial(5))
