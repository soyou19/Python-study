# 第 35 课示例：识别“照片文件夹”
# 运行：python 0035-photo-folders.py
# 先在脚本旁建立小型练习目录，再扫描它（不会扫描整个 C 盘）。
import os
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent / 'ch17-photo-walk-demo'


def make_demo():
    trip = BASE / '旅行'
    trip.mkdir(parents=True, exist_ok=True)
    for name in ('a.png', 'b.jpg', 'c.png'):
        Image.new('RGB', (800, 600), '#8fc4c6').save(trip / name)
    (trip / 'notes.txt').write_text('行程', encoding='utf-8')
    (trip / '名单.txt').write_text('名单', encoding='utf-8')

    small = BASE / '小图'
    small.mkdir(exist_ok=True)
    for name in ('s1.png', 's2.jpg'):
        Image.new('RGB', (300, 300), '#e7b36e').save(small / name)

    half = BASE / '正好一半'
    half.mkdir(exist_ok=True)
    for name in ('p1.png', 'p2.jpg'):
        Image.new('RGB', (800, 600), '#c6c9b8').save(half / name)
    (half / '说明.txt').write_text('说明', encoding='utf-8')
    (half / '清单.txt').write_text('清单', encoding='utf-8')


def find_photo_folders(root):
    for foldername, subfolders, filenames in os.walk(root):
        photo_count = 0
        other_count = 0
        for filename in filenames:
            path = Path(foldername) / filename
            if path.suffix.lower() not in ('.png', '.jpg'):
                other_count += 1
                continue
            try:
                with Image.open(path) as im:
                    width, height = im.size
            except OSError:
                other_count += 1          # 后缀像图片，但文件打不开
                continue
            if width > 500 and height > 500:
                photo_count += 1
            else:
                other_count += 1
        if photo_count > other_count:       # 超过半数文件是照片
            print(os.path.abspath(foldername))


make_demo()
find_photo_folders(BASE)
