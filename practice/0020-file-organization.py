"""第 20 课示例：在临时沙盒里练习复制、移动、改名和遍历。

运行：python 0020-file-organization.py
所有操作都发生在 tempfile.TemporaryDirectory() 创建的临时文件夹里，
程序退出时它会自动清理，不会碰你的真实文件。
"""

import os
import shutil
import tempfile


def show_path(path, start):
    """把绝对路径变成适合在屏幕上看的相对路径。"""
    return os.path.relpath(path, start).replace(os.sep, "/")


with tempfile.TemporaryDirectory() as sandbox:
    reports = os.path.join(sandbox, "reports")
    march = os.path.join(reports, "2024", "march")
    drafts = os.path.join(reports, "drafts")
    os.makedirs(march)
    os.makedirs(drafts)

    def write_file(path, text):
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

    write_file(os.path.join(reports, "summary.txt"), "summary")
    write_file(os.path.join(march, "sales.txt"), "sales")
    write_file(os.path.join(drafts, "old.txt"), "draft")

    # 1. copy：复制单个文件，并给它一个新名字。
    copied = shutil.copy(
        os.path.join(reports, "summary.txt"),
        os.path.join(sandbox, "summary_copy.txt"),
    )
    print("复制单个文件：", show_path(copied, sandbox))

    # 2. copytree：把整棵 reports 文件夹复制成 reports_backup。
    clone = os.path.join(sandbox, "reports_backup")
    shutil.copytree(reports, clone)
    print("复制整棵目录树：", os.path.basename(clone))

    # 3. move：在副本里把 old.txt 改名为 archive.txt。
    old = os.path.join(clone, "drafts", "old.txt")
    new = os.path.join(clone, "drafts", "archive.txt")
    shutil.move(old, new)
    print("改名后：", show_path(new, sandbox))

    # 4. os.walk：逐层访问 clone 里的每个文件夹。
    print("副本里的文件：")
    for folder, subfolders, filenames in os.walk(clone):
        subfolders.sort()
        for name in sorted(filenames):
            print(" ", show_path(os.path.join(folder, name), clone))

    # 5. rmtree：只删除自己刚创建的 scratch 文件夹。
    scratch = os.path.join(sandbox, "scratch")
    os.makedirs(scratch)
    write_file(os.path.join(scratch, "junk.txt"), "junk")
    print("准备删除（仅在沙盒内）：", show_path(scratch, sandbox))
    shutil.rmtree(scratch)
    print("scratch 还在吗？", os.path.exists(scratch))

print("临时沙盒已自动清理。")
