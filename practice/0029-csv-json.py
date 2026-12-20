"""第 29 课 · CSV、JSON 与 API 数据 —— 可运行的综合示例（离线）。

直接运行：python 0029-csv-json.py
它会在同目录的 0029-output 文件夹里创建样例文件，不需要联网或 API key。
"""

import csv
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE / '0029-output'
OUT.mkdir(exist_ok=True)

# ---------- 1. csv.reader：把 CSV 读成「列表的列表」 ----------
fruits_csv = OUT / 'fruits.csv'
fruits_csv.write_text(
    'fruit,price,count\n苹果,3.5,4\n香蕉,2,6\n', encoding='utf-8')

with open(fruits_csv, encoding='utf-8', newline='') as f:
    rows = list(csv.reader(f))

print('1) 表头：', rows[0])
print('   rows[1][2] =', rows[1][2], '类型：', type(rows[1][2]).__name__)
for row in rows[1:]:
    print('   ', row[0], '有', int(row[2]), '个')

# ---------- 2. 逐行读：reader.line_num 是当前行号（从 1 开始） ----------
with open(fruits_csv, encoding='utf-8', newline='') as f:
    reader = csv.reader(f)
    for row in reader:
        print('2)', reader.line_num, row[0])

# ---------- 3. csv.writer：含逗号的格子会被自动加上引号 ----------
out_csv = OUT / 'out.csv'
with open(out_csv, 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['水果', '价格'])
    writer.writerow(['苹果', '3.5'])
    writer.writerow(['Hello, world!', '2'])
print('3) out.csv 的内容：')
print(out_csv.read_text(encoding='utf-8').rstrip())

# ---------- 4. delimiter 和 lineterminator：TSV，每行后空一行 ----------
tsv = OUT / 'fruits.tsv'
with open(tsv, 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f, delimiter='\t', lineterminator='\n\n')
    writer.writerow(['苹果', '3.5', '4'])
    writer.writerow(['香蕉', '2', '6'])
print('4) fruits.tsv 的原始文本：', repr(tsv.read_text(encoding='utf-8')))

# ---------- 5. json.loads / json.dumps：JSON 字符串 ⇄ Python 值 ----------
text = '{"city": "成都", "days": [22, 18], "rain": false}'
data = json.loads(text)
print('5) 城市：', data['city'], '| 第二天气温：', data['days'][1], '| 下雨：', data['rain'])
print('   变回 JSON：', json.dumps(data, ensure_ascii=False))

# ---------- 6. 离线天气样例：一层层按下标取字段 ----------
weather_text = '''
{
  "daily": {
    "time": ["2026-12-20", "2026-12-21", "2026-12-22"],
    "temperature_2m_max": [-0.4, 1.6, 1.1],
    "temperature_2m_min": [-10.2, -8.7, -8.8]
  }
}
'''
weather = json.loads(weather_text)
daily = weather['daily']
labels = ['今天', '明天', '后天']
print('6) 离线天气样例（北京一次真实返回的节选）：')
for i in range(3):
    print('   ', labels[i], daily['time'][i],
          '最高', daily['temperature_2m_max'][i], '℃',
          '最低', daily['temperature_2m_min'][i], '℃')

print()
print('想联网取真实天气？运行同目录的 0029-weather-live.py。')
