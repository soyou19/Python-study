"""第 28 课示例：用 python-docx 读段落和 Run，并生成一客一页的邀请函。

运行前安装：pip install python-docx
在终端进入 practice 文件夹后运行：python 0028-word-processing.py
产物写到同目录的 0028-output 文件夹，不会改动样本文件。
"""

from pathlib import Path

import docx
from docx.enum.text import WD_BREAK
from docx.shared import Inches

BASE = Path(__file__).resolve().parent
OUT = BASE / "0028-output"
OUT.mkdir(exist_ok=True)

# 1) 读取：Document -> paragraphs -> runs
doc = docx.Document(BASE / "0028-demo.docx")
print("段落数:", len(doc.paragraphs))
for i, para in enumerate(doc.paragraphs):
    print(i, "|", para.style.name, "|", para.text)
mixed = doc.paragraphs[1]
print("第 2 段有", len(mixed.runs), "个 Run：")
for run in mixed.runs:
    print("  ", repr(run.text), "| bold =", run.bold, "| italic =", run.italic)

# 2) 改样式，另存一份（原文件 0028-demo.docx 保持不变）
doc.paragraphs[0].style = "Quote"
mixed.runs[1].underline = True
doc.save(OUT / "restyled.docx")
check = docx.Document(OUT / "restyled.docx")
print("另存后第 1 段的样式:", check.paragraphs[0].style.name)
print("另存后加粗 Run 的下划线:", check.paragraphs[1].runs[1].underline)

# 3) 写：每位客人一页的邀请函
guests = [
    name.strip()
    for name in (BASE / "0028-guests.txt").read_text(encoding="utf-8").splitlines()
    if name.strip()
]
badge = BASE / "0028-invitation-badge.png"

invite = docx.Document()  # 新的空白文档
for index, guest in enumerate(guests):
    invite.add_heading("邀请函", 0)  # 0 = Title 样式
    invite.add_picture(str(badge), width=Inches(2.4))
    invite.add_paragraph(f"亲爱的 {guest}：")
    invite.add_paragraph("诚邀您参加 Python 自动化课堂的结业茶话会。")
    line = invite.add_paragraph()
    line.add_run("时间：").bold = True
    line.add_run("12 月 28 日 19:00")
    line.add_run("　地点：").bold = True
    line.add_run("图书馆 204 室")
    invite.add_paragraph("期待与你见面！")
    if index < len(guests) - 1:  # 最后一位后面不用加分页符
        end = invite.add_paragraph()
        end.add_run().add_break(WD_BREAK.PAGE)  # 分页，而不是普通换行

invite.save(OUT / "invitations.docx")
print("已生成邀请函: 0028-output/invitations.docx")
print("客人数:", len(guests), "| 插入的分页符:", len(guests) - 1)
