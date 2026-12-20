"""第 27 课示例：用 pypdf 读取、旋转、加水印、加密，并合并报告。

运行前安装：pip install pypdf
在终端进入 practice 文件夹后运行：python 0027-pdf-processing.py
所有产物都写到同目录的 0027-output 文件夹，不会改动样本文件。
"""

import os
from pathlib import Path

from pypdf import PdfReader, PdfWriter

BASE = Path(__file__).resolve().parent
OUT = BASE / "0027-output"
OUT.mkdir(exist_ok=True)

# 1) 读文本：一页就是一个 Page 对象
reader = PdfReader(BASE / "0027-notice.pdf")
print("《0027-notice.pdf》一共", len(reader.pages), "页")
print("第 1 页文本：")
print(reader.pages[0].extract_text())

# 2) 复制一份，把第 1 页顺时针旋转 90 度
writer = PdfWriter()
page = PdfReader(BASE / "0027-notice.pdf").pages[0]
page.rotate(90)
writer.add_page(page)
with open(OUT / "rotated.pdf", "wb") as f:
    writer.write(f)
print("旋转后的角度:", PdfReader(OUT / "rotated.pdf").pages[0].rotation)

# 3) 给第 1 页叠上水印，再补回原来的第 2 页
source = PdfReader(BASE / "0027-notice.pdf")
watermark = PdfReader(BASE / "0027-watermark.pdf").pages[0]
first = source.pages[0]
first.merge_page(watermark)
writer2 = PdfWriter()
writer2.add_page(first)
writer2.add_page(source.pages[1])
with open(OUT / "watermarked.pdf", "wb") as f:
    writer2.write(f)

# 4) 加密副本，再分别用错口令和正确口令试一次
protected = PdfWriter()
for page in reader.pages:
    protected.add_page(page)
protected.encrypt("rosebud")
with open(OUT / "protected.pdf", "wb") as f:
    protected.write(f)

locked = PdfReader(OUT / "protected.pdf")
print("is_encrypted:", locked.is_encrypted)
print("用错口令的结果:", locked.decrypt("wrong"))
print("用 rosebud 解密成功:", bool(locked.decrypt("rosebud")))
print("解密后读到第一行:", locked.pages[0].extract_text().splitlines()[0])

# 5) 小项目：合并 0027-reports 里所有 PDF，跳过各自的封面（第 0 页）
reports_dir = BASE / "0027-reports"
pdf_files = [name for name in os.listdir(reports_dir) if name.endswith(".pdf")]
pdf_files.sort(key=str.lower)
merged = PdfWriter()
for name in pdf_files:
    report = PdfReader(reports_dir / name)
    for page_num in range(1, len(report.pages)):
        merged.add_page(report.pages[page_num])
    print(name, "有", len(report.pages), "页，加入", max(len(report.pages) - 1, 0), "页")
with open(OUT / "all-reports.pdf", "wb") as f:
    merged.write(f)
print("合并后共", len(PdfReader(OUT / "all-reports.pdf").pages), "页")
