"""第 37 课 · 自动填表计划的离线干跑。

运行：python 0037-gui-automation-projects.py
本文件不导入 pyautogui，不会移动鼠标、按键盘或提交任何表单。
它只把每个人要执行的动作排成清单，帮你先核对逻辑。
这些姓名和备注都是虚构的测试数据。
"""

formData = [
    {"name": "测试甲", "fear": "公开演讲", "source": "wand",
     "robocop": 2, "comments": "虚构数据，仅供练习。"},
    {"name": "测试乙", "fear": "蜜蜂", "source": "crystal ball",
     "robocop": 4, "comments": "不要填真实信息。"},
    {"name": "测试丙", "fear": "断电", "source": "money",
     "robocop": 1, "comments": "先在测试页面核对。"},
]

SOURCE_KEYS = {
    "wand": ["down"],
    "amulet": ["down", "down"],
    "crystal ball": ["down", "down", "down"],
    "money": ["down", "down", "down", "down"],
}


def robocop_keys(choice):
    """返回选择 RoboCop 选项后按 Tab 的按键列表。"""
    if choice == 1:
        return [" ", "\t"]              # 第一个选项用空格选中
    return ["right"] * (choice - 1) + ["\t"]


def text_action(text):
    """模拟 typewrite：文本后加 Tab，跳到下一项。"""
    return "typewrite(" + repr(text + "\t") + ")"


for person in formData:
    print("=== " + person["name"] + " ===")
    print("1. click(nameField)  # 点击 Name 输入框")
    print("2. " + text_action(person["name"]))
    print("3. " + text_action(person["fear"]))
    print("4. typewrite(" + repr(SOURCE_KEYS[person["source"]] + ["\t"]) + ")")
    print("5. typewrite(" + repr(robocop_keys(person["robocop"])) + ")")
    print("6. " + text_action(person["comments"]))
    print("7. press('enter')  # 提交")
    print("8. 等页面加载后 click(submitAnotherLink)  # 回到空表单")
    print()

print("干跑结束：没有移动真实鼠标，也没有提交任何表单。")
