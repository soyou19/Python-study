# 第 09 课补充：用 sys.exit() 结束程序（教材 §2.9）
# 运行方式：python practice/0009-sys-exit.py
# 输入 exit 并回车，程序会立刻结束。

import sys

while True:
    answer = input('输入 exit 结束：')
    if answer == 'exit':
        sys.exit()
    print('你输入了：' + answer)
