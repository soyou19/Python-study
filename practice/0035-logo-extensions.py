# 第 35 课示例：扩展徽标脚本——GIF/BMP、大小写扩展名、太小的图跳过
# 运行：python 0035-logo-extensions.py
# 会自己准备素材，结果存到 ch17-logo-extension-demo/with_logo/。
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent / 'ch17-logo-extension-demo'
source = BASE / 'input'
out = BASE / 'with_logo'
source.mkdir(parents=True, exist_ok=True)
out.mkdir(parents=True, exist_ok=True)

# 演示素材（真实使用时换成你自己的图片）
for name, size, color in [
    ('wide.png', (360, 240), '#d8a25e'),
    ('banner.PNG', (500, 400), '#6c8c9c'),
    ('photo.jpg', (500, 350), '#99b39d'),
    ('trip.bmp', (480, 320), '#c0a5b8'),
    ('motion.gif', (320, 240), '#b8c4c0'),
    ('small.png', (100, 100), '#d8a25e'),
]:
    Image.new('RGB', size, color).save(source / name)

badge = Image.new('RGBA', (64, 64), (255, 255, 255, 0))
center = Image.new('RGBA', (32, 32), (180, 86, 51, 255))
badge.paste(center, (16, 16))
badge.save(source / 'logo.png')

logo = Image.open(source / 'logo.png')
logo_w, logo_h = logo.size
EXTS = ('.png', '.jpg', '.gif', '.bmp')
SIZE = 300

for path in sorted(source.iterdir()):
    if path.name == 'logo.png' or path.suffix.lower() not in EXTS:
        continue

    im = Image.open(path)
    w, h = im.size
    if max(w, h) > SIZE:
        scale = SIZE / max(w, h)
        w = int(w * scale)
        h = int(h * scale)
        im = im.resize((w, h))

    # 扩展：底图宽、高必须都至少是徽标的两倍，否则不贴
    if w < 2 * logo_w or h < 2 * logo_h:
        print(path.name, '太小，跳过')
        continue

    if im.mode not in ('RGB', 'RGBA'):
        im = im.convert('RGBA')
    x = w - logo_w
    y = h - logo_h
    im.paste(logo, (x, y), logo)
    if path.suffix.lower() == '.jpg':
        im = im.convert('RGB')
    im.save(out / path.name)
    print(path.name, '->', (w, h))

logo.close()
