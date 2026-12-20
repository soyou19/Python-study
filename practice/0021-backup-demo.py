"""第 21 课项目 2 示例：给文件夹创建带编号的 ZIP 备份。

运行：python 0021-backup-demo.py
程序在临时沙盒里创建 project 文件夹，连续备份两次，再检查 ZIP 内容。
备份放在源文件夹之外的 backups 文件夹里，避免把旧备份也装进新备份。
"""

import os
import tempfile
import zipfile


def backup_to_zip(folder, backup_dir):
    folder = os.path.abspath(folder)
    backup_dir = os.path.abspath(backup_dir)
    os.makedirs(backup_dir, exist_ok=True)
    base = os.path.basename(folder)

    number = 1
    while True:
        zip_name = base + "_" + str(number) + ".zip"
        zip_path = os.path.join(backup_dir, zip_name)
        if not os.path.exists(zip_path):
            break
        number += 1

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for folder_name, subfolders, filenames in os.walk(folder):
            for filename in sorted(filenames):
                path = os.path.join(folder_name, filename)
                zf.write(path, arcname=os.path.relpath(path, folder))
            # 把子文件夹本身也写成目录条目，这样空文件夹也能保留。
            for subfolder in sorted(subfolders):
                path = os.path.join(folder_name, subfolder)
                zf.write(path, arcname=os.path.relpath(path, folder))
    print("已创建：", zip_name)


with tempfile.TemporaryDirectory() as sandbox:
    project = os.path.join(sandbox, "project")
    os.makedirs(os.path.join(project, "chapters"))
    os.makedirs(os.path.join(project, "empty_notes"))
    for name, text in [
        ("README.txt", "project readme"),
        ("chapters/ch01.txt", "chapter 1"),
        ("chapters/ch02.txt", "chapter 2"),
    ]:
        path = os.path.join(project, *name.split("/"))
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

    backups = os.path.join(sandbox, "backups")
    backup_to_zip(project, backups)
    backup_to_zip(project, backups)
    print("备份文件夹里：", sorted(os.listdir(backups)))

    latest = os.path.join(backups, "project_2.zip")
    with zipfile.ZipFile(latest) as zf:
        print("project_2.zip 的条目：")
        for name in sorted(zf.namelist()):
            print(" ", name)
