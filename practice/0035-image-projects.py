# 第 35 课示例：批量生成带鲜花装饰的定制座位卡
# 运行：python 0035-image-projects.py
# 结果保存在脚本旁边的 ch17-seat-cards 文件夹。
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 288, 360          # 教材按 72 像素/英寸计算：4×5 英寸
FONT_PATH = 'C:/Windows/Fonts/msyh.ttc'
GUESTS = ['小明', '小红', '阿杰']
OUT = Path(__file__).resolve().parent / 'ch17-seat-cards'
OUT.mkdir(exist_ok=True)

def draw_flower(draw, cx, cy):
    # 六片花瓣：中心在 (cx, cy)，再盖一个金色花心
    for dx, dy in [(0, -24), (21, -12), (21, 12), (0, 24), (-21, 12), (-21, -12)]:
        draw.ellipse((cx + dx - 18, cy + dy - 18, cx + dx + 18, cy + dy + 18),
                     fill='#e9b7a5', outline='#b45633', width=1)
    draw.ellipse((cx - 17, cy - 17, cx + 17, cy + 17),
                 fill='#e7b36e', outline='#b45633', width=1)

name_font = ImageFont.truetype(FONT_PATH, 44)
small_font = ImageFont.truetype(FONT_PATH, 18)

for number, name in enumerate(GUESTS, start=1):
    im = Image.new('RGB', (WIDTH, HEIGHT), '#fbf3df')
    draw = ImageDraw.Draw(im)

    # 黑色外框：沿它剪裁，每张卡就能一样大
    draw.rectangle((6, 6, WIDTH - 7, HEIGHT - 7), outline='black', width=2)
    draw.rectangle((18, 18, WIDTH - 19, HEIGHT - 19), outline='#c9a56b', width=1)

    draw_flower(draw, WIDTH // 2, 92)
    draw.text((WIDTH // 2, 212), name, font=name_font, fill='#172522', anchor='mm')
    draw.line((70, 264, 218, 264), fill='#b45633', width=1)
    draw.text((WIDTH // 2, 291), '欢迎入席', font=small_font, fill='#854022', anchor='mm')

    filename = 'seat-' + str(number).zfill(2) + '.png'
    im.save(OUT / filename)
    print('已生成', filename, '→', name)
