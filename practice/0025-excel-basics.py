# 第 25 课 · Excel 基础：openpyxl 读写
# 运行：python practice/0025-excel-basics.py
# 第一次运行会生成 0025-sales.xlsx（小销售表）；
# 再按条件改价，另存为 0025-sales-updated.xlsx，绝不覆盖原文件。

from pathlib import Path
import openpyxl

HERE = Path(__file__).resolve().parent          # 生成的文件放在脚本旁边
sales_file = HERE / "0025-sales.xlsx"
updated_file = HERE / "0025-sales-updated.xlsx"

# 1) 准备一张小销售表（平时，这张表是别人已经做好的 Excel 文件）
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "销售记录"
ws.append(["产品", "每磅价格", "磅数"])
ws.append(["Apple", 1.50, 10])
ws.append(["Garlic", 2.00, 20])
ws.append(["Celery", 1.00, 15])
ws.append(["Lemon", 1.10, 12])
ws.append(["Garlic", 2.00, 8])
wb.save(sales_file)

# 2) 重新从磁盘打开，按名字找到工作表
wb = openpyxl.load_workbook(sales_file)
print("工作表：", wb.sheetnames)
ws = wb["销售记录"]
print("行数、列数：", ws.max_row, ws.max_column)
print("B2：", ws["B2"].value, "| C2：", ws.cell(row=2, column=3).value)

# 3) 逐行读取：min_row=2 跳过第 1 行表头；values_only 只拿值
for row in ws.iter_rows(min_row=2, values_only=True):
    print(row)

# 4) 按条件批量改价：先把“谁要改成多少”放进字典
PRICE_UPDATES = {"Garlic": 3.07, "Celery": 1.19, "Lemon": 1.27}
for row in range(2, ws.max_row + 1):             # +1 才会走到最后一行
    name = ws.cell(row=row, column=1).value
    if name in PRICE_UPDATES:
        ws.cell(row=row, column=2).value = PRICE_UPDATES[name]

# 5) 只把修改保存在新文件里，原表还在
wb.save(updated_file)

# 6) 再打开新文件，核对改后的价格
check = openpyxl.load_workbook(updated_file)
check_ws = check["销售记录"]
prices = [check_ws.cell(row=r, column=2).value for r in range(2, check_ws.max_row + 1)]
print("改价后的 B 列：", prices)
print("已保存：", updated_file.name)
