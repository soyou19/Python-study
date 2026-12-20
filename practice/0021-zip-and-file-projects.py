"""第 21 课示例 1：在临时沙盒里读取、解压和创建 ZIP。

运行：python 0021-zip-and-file-projects.py
程序只在临时文件夹里读写，退出时自动清理。
"""

import os
import tempfile
import zipfile

with tempfile.TemporaryDirectory() as sandbox:
    notes = os.path.join(sandbox, "notes")
    os.makedirs(notes)
    with open(os.path.join(notes, "todo.txt"), "w", encoding="utf-8") as f:
        f.write("买牛奶，写周报。")
    with open(os.path.join(notes, "readme.md"), "w", encoding="utf-8") as f:
        f.write("# 我的笔记")

    # 创建 ZIP：第二个参数 "w" 表示新建（会清空同名旧归档）。
    zip_path = os.path.join(sandbox, "notes.zip")
    with zipfile.ZipFile(zip_path, "w") as zf:
        zf.write(
            os.path.join(notes, "todo.txt"),
            arcname="notes/todo.txt",
            compress_type=zipfile.ZIP_DEFLATED,
        )
        zf.write(
            os.path.join(notes, "readme.md"),
            arcname="notes/readme.md",
            compress_type=zipfile.ZIP_DEFLATED,
        )

    # 读取清单和某个文件的信息。
    with zipfile.ZipFile(zip_path) as zf:
        print("归档里有：", zf.namelist())
        info = zf.getinfo("notes/todo.txt")
        print("todo.txt 原始字节数：", info.file_size)

    # 解压全部内容到指定文件夹（不存在会自动创建）。
    target = os.path.join(sandbox, "unzipped")
    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(target)

    print("解压出的文件：")
    for folder, subfolders, filenames in os.walk(target):
        subfolders.sort()
        for name in sorted(filenames):
            relative = os.path.relpath(os.path.join(folder, name), target)
            print(" ", relative.replace(os.sep, "/"))

    # 追加：用 "a" 模式，原有内容仍然保留。
    extra = os.path.join(sandbox, "extra.txt")
    with open(extra, "w", encoding="utf-8") as f:
        f.write("后加的文件\n")
    with zipfile.ZipFile(zip_path, "a") as zf:
        zf.write(extra, arcname="extra.txt", compress_type=zipfile.ZIP_DEFLATED)

    with zipfile.ZipFile(zip_path) as zf:
        print("追加后：", zf.namelist())
