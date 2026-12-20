"""第 36 课 · 只读探针（可选，需要 pyautogui）。

先安装：python -m pip install pyautogui
再运行：python 0036-pyautogui-readonly.py
它只读取屏幕分辨率和鼠标当前位置；不移动鼠标、不点击、不按键。
"""

import sys
import time

try:
    import pyautogui
except ImportError:
    print("还没有安装 pyautogui。请先运行：python -m pip install pyautogui")
    sys.exit(1)

pyautogui.PAUSE = 1
pyautogui.FAILSAFE = True

print("3 秒后只读取信息。不要点击；按 Ctrl-C 可以取消。")
time.sleep(3)
print("屏幕大小 (宽, 高):", pyautogui.size())
print("鼠标当前位置 (x, y):", pyautogui.position())
print("读取完成：这个探针没有移动鼠标，也没有点击。")
