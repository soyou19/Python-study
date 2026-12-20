"""第 29 课项目：把一个 Excel 工作簿的每张工作表导出成 CSV。

需要 openpyxl。如果还没装，先在终端运行：pip install openpyxl
读取同目录的 0029-prices.xlsx，每个工作表写一个 CSV 到 0029-output/。
运行：python 0029-excel-to-csv.py
"""

import csv
from pathlib import Path
from openpyxl import load_workbook

BASE = Path(__file__).resolve().parent
OUT = BASE / '0029-output'
OUT.mkdir(exist_ok=True)

for excel_path in BASE.glob('0029-*.xlsx'):
    wb = load_workbook(excel_path, data_only=True)
    for sheet in wb.worksheets:
        out_path = OUT / (excel_path.stem + '_' + sheet.title + '.csv')
        with open(out_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            for row in sheet.iter_rows(values_only=True):
                writer.writerow(row)
        print('已写出', out_path.name)
    wb.close()
