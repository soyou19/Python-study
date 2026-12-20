"""第 36 课 · PyAutoGUI 坐标干跑单（不碰真实鼠标）。

运行：python 0036-pyautogui-basics.py
本文件只用普通 Python 算坐标，不导入 pyautogui，也不会移动你的鼠标。
SCREEN_WIDTH 和 SCREEN_HEIGHT 是假定的屏幕尺寸；真实值要用 pyautogui.size() 读取。
"""

SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080

x, y = 100, 100
print("起点:", (x, y))

# 模拟 moveTo(100, 100)：移动到绝对坐标。
x, y = 100, 100
print("moveTo(100, 100) 后:", (x, y))

# 模拟 moveRel(50, 20)：在当前位置上再加偏移。
x, y = x + 50, y + 20
print("moveRel(50, 20) 后:", (x, y))

inside = 0 <= x < SCREEN_WIDTH and 0 <= y < SCREEN_HEIGHT
print("还在屏幕内吗？", inside)

# 这只是一次推演，真实鼠标没有移动。
# 试试把 x + 50 改成 x - 20，把 y + 20 改成 y + 40，再运行一次。
