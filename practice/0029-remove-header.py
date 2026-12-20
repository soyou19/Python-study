"""第 29 课项目：删掉 CSV 的表头（单文件安全版）。

读取同目录的 0029-students.csv，跳过 line_num == 1 的表头，
把其余行写到 0029-output/headerRemoved/0029-students.csv。原文件不会被修改。
运行：python 0029-remove-header.py
"""

import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
src = BASE / '0029-students.csv'
out_dir = BASE / '0029-output' / 'headerRemoved'
out_dir.mkdir(parents=True, exist_ok=True)

rows = []
with open(src, encoding='utf-8', newline='') as f:
    reader = csv.reader(f)
    for row in reader:
        if reader.line_num == 1:
            continue
        rows.append(row)

dest = out_dir / src.name
with open(dest, 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(rows)      # writerows：一次把 rows 里的每一行都写出去

print('表头已跳过；写入了', len(rows), '行数据')
print('输出文件：', dest)
