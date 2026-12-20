"""第 23 课示例：用 BeautifulSoup 从 HTML 里挑出标题和链接。

用法：
    python 0023-web-requests-soup.py
        解析内置的离线示例页面（不需要联网）。
    python 0023-web-requests-soup.py https://example.com
        先用 requests 下载这个地址，再解析。
"""

import sys

import requests
from bs4 import BeautifulSoup

SAMPLE_HTML = """<!doctype html>
<html lang="zh-CN">
<head><title>Python 小书架</title></head>
<body>
  <p class="lead">今天读什么？</p>
  <ul id="books">
    <li><a class="book" href="/book/1">Python 编程快速上手</a></li>
    <li><a class="book" href="/book/2">流畅的 Python</a></li>
  </ul>
  <p><a href="/about">关于这个小书架</a></p>
</body>
</html>"""


def show_books(html):
    """从 HTML 文本中找出页面标题和每本书的链接。"""
    soup = BeautifulSoup(html, "html.parser")
    print(f"页面标题：{soup.title.get_text()}")
    for link in soup.select("#books a.book"):
        print(f"{link.get_text()} → {link.get('href')}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        res = requests.get(sys.argv[1], timeout=10)
        res.raise_for_status()
        print(f"状态码：{res.status_code}")
        html = res.text
    else:
        html = SAMPLE_HTML
    show_books(html)
