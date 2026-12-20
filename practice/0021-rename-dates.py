"""第 21 课项目 1 示例：美国日期文件名 -> 欧洲日期文件名。

运行：python 0021-rename-dates.py
程序先打印“会改名”的彩排清单，再在临时沙盒里真的改名；
不会碰你的真实文件夹。
"""

import os
import re
import shutil
import tempfile

# 分组 1 到 5 分别是：日期前、月、日、年、日期后。
# (?:...) 只分组、不单独编号；年份只匹配 1900–2099。
date_pattern = re.compile(
    r"^(.*?)((?:0|1)?\d)-((?:0|1|2|3)?\d)-((?:19|20)\d\d)(.*?)$"
)


def rename_dates(folder, dry_run=True):
    """把 folder 里的美国日期文件名改成欧洲日期；默认只彩排。"""
    for old_name in sorted(os.listdir(folder)):
        old_path = os.path.join(folder, old_name)
        if not os.path.isfile(old_path):
            continue
        match = date_pattern.search(old_name)
        if match is None:
            continue
        before, month, day, year, after = match.groups()
        new_name = before + day + "-" + month + "-" + year + after
        new_path = os.path.join(folder, new_name)
        if new_name == old_name or os.path.exists(new_path):
            print("跳过：", old_name)
            continue
        if dry_run:
            print("会改名：", old_name, "->", new_name)
        else:
            shutil.move(old_path, new_path)
            print("已改名：", old_name, "->", new_name)


with tempfile.TemporaryDirectory() as sandbox:
    for name in [
        "sales_04-05-2024.txt",
        "report-12-31-2023.csv",
        "03-09-2021 notes.md",
        "no-date.txt",
    ]:
        with open(os.path.join(sandbox, name), "w", encoding="utf-8") as f:
            f.write("demo")

    print("== 先彩排 ==")
    rename_dates(sandbox, dry_run=True)
    print("== 再改名 ==")
    rename_dates(sandbox, dry_run=False)
    print("== 结果 ==")
    for name in sorted(os.listdir(sandbox)):
        print(name)
