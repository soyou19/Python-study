# 第 26 课 · Excel 进阶：样式、公式与图表
# 运行：python practice/0026-excel-advanced.py
# 生成 0026-multiplication-table.xlsx：6×6 乘法表（公式）、样式、合并、冻结窗格和条形图。

from pathlib import Path
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, Reference

N = 6
HERE = Path(__file__).resolve().parent
out_file = HERE / "0026-multiplication-table.xlsx"

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "乘法表"

# 1) 第 1 行和第 A 列放乘数标签（A1 写一个乘号）
ws.cell(row=1, column=1, value="×")
for n in range(1, N + 1):
    ws.cell(row=1, column=n + 1, value=n)
    ws.cell(row=n + 1, column=1, value=n)

# 2) 公式：每一个积都由“列标题 × 行标题”算出来
for r in range(2, N + 2):
    for c in range(2, N + 2):
        col = get_column_letter(c)
        ws.cell(row=r, column=c, value=f"={col}1*A{r}")

# 3) 样式：表头用白色粗体 + 深青底，全部居中；A 列标签也加粗
header_font = Font(bold=True, color="FFFFFF")
header_fill = PatternFill("solid", fgColor="1D6668")
center = Alignment(horizontal="center")
for c in range(1, N + 2):
    cell = ws.cell(row=1, column=c)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = center
for r in range(2, N + 2):
    cell = ws.cell(row=r, column=1)
    cell.font = Font(bold=True)
    cell.alignment = center

# 4) 列宽：每列 7 个字符宽
for c in range(1, N + 2):
    ws.column_dimensions[get_column_letter(c)].width = 7

# 5) 冻结窗格：冻结第 1 行和 A 列（B2 的上方和左方）
ws.freeze_panes = "B2"

# 6) 在表格右边放一个合并的标题，再放一张条形图
ws.merge_cells("I2:K2")
ws["I2"] = "6 × 6 乘法表"
ws["I2"].font = Font(size=16, bold=True)
ws["I2"].alignment = Alignment(horizontal="center")

chart = BarChart()
chart.title = "5 的乘法结果"
chart.x_axis.title = "乘数"
chart.y_axis.title = "积"
data = Reference(ws, min_col=2, min_row=6, max_col=7)       # 第 6 行：5×1 到 5×6
cats = Reference(ws, min_col=2, min_row=1, max_col=7)       # 第 1 行：类别 1 到 6
chart.add_data(data, from_rows=True, titles_from_data=False)   # 这一行横向排列，所以按行取系列
chart.set_categories(cats)
chart.legend = None
chart.width = 15
chart.height = 8
ws.add_chart(chart, "I4")

wb.save(out_file)
print("已保存：", out_file.name)

# 7) 读回来核对：公式、样式、合并、冻结
check = openpyxl.load_workbook(out_file)
cs = check["乘法表"]
print("B2 的公式：", cs["B2"].value)
print("F7 的公式：", cs["F7"].value)
print("A1 粗体：", cs["A1"].font.bold)
print("合并区域：", [str(r) for r in cs.merged_cells.ranges])
print("冻结窗格：", cs.freeze_panes)

# 8) data_only=True 读的是缓存结果：openpyxl 不会算公式，此时还没有缓存
only = openpyxl.load_workbook(out_file, data_only=True)
print("data_only 读 B2：", only["乘法表"]["B2"].value)
