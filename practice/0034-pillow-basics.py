# 第 34 课示例：批量给图片缩小并加上透明徽标
# 运行：python 0034-pillow-basics.py
# 脚本会自己准备练习素材，结果存到 ch17-logo-demo/with_logo/。
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent / 'ch17-logo-demo'
source = BASE / 'input'
out = BASE / 'with_logo'
source.mkdir(parents=True, exist_ok=True)
out.mkdir(parents=True, exist_ok=True)

# --- 准备演示素材（做真实项目时换成你自己的图片） ---
for name, size, color in [
    ('wide.png', (360, 240), '#d8a25e'),
    ('tall.png', (240, 420), '#6c8c9c'),
]:
    Image.new('RGB', size, color).save(source / name)

badge = Image.new('RGBA', (64, 64), (255, 255, 255, 0))
center = Image.new('RGBA', (32, 32), (180, 86, 51, 255))
badge.paste(center, (16, 16))
badge.save(source / 'logo.png')

# --- 批量缩放并加徽标 ---
logo = Image.open(source / 'logo.png')
logo_w, logo_h = logo.size
SIZE = 300

for path in sorted(source.iterdir()):
    if path.name == 'logo.png' or path.suffix.lower() not in ('.png', '.jpg'):
        continue

    im = Image.open(path)
    w, h = im.size

    if max(w, h) > SIZE:
        scale = SIZE / max(w, h)
        w = int(w * scale)
        h = int(h * scale)
        im = im.resize((w, h))

    x = w - logo_w
    y = h - logo_h
    im.paste(logo, (x, y), logo)
    im.save(out / path.name)
    print(path.name, '->', (w, h), '徽标左上角', (x, y))

logo.close()
