# 第 19 课：多重剪贴板（教材 §8.6 项目）
# 先安装 pyperclip：pip install pyperclip
# 用法（在终端里运行）：
#   python practice/0019-multiclipboard.py save spam   # 把当前剪贴板内容存到关键字 spam
#   python practice/0019-multiclipboard.py spam        # 把关键字 spam 的内容放回剪贴板
#   python practice/0019-multiclipboard.py list        # 把所有关键字放进剪贴板

import os
import shelve
import sys

import pyperclip

base = os.path.dirname(os.path.abspath(__file__))
mcb_path = os.path.join(base, '0019_mcb')

with shelve.open(mcb_path) as mcb_shelf:
    if len(sys.argv) == 3 and sys.argv[1].lower() == 'save':
        mcb_shelf[sys.argv[2]] = pyperclip.paste()
    elif len(sys.argv) == 2:
        if sys.argv[1].lower() == 'list':
            pyperclip.copy(str(list(mcb_shelf.keys())))
        elif sys.argv[1] in mcb_shelf:
            pyperclip.copy(mcb_shelf[sys.argv[1]])
        else:
            print('没有这个关键字：', sys.argv[1])
