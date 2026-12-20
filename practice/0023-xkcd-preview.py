"""第 23 课项目预演：沿着 Prev 链接，收集每一页的漫画图片地址。

这里用本地小字典模拟网页，不真的联网：把真正的 requests.get(url).text
换成 PAGES[url]，就能离线核对循环和选择器。
"""

from urllib.parse import urljoin

from bs4 import BeautifulSoup

PAGES = {
    "https://comics.example/3/": """<html><body>
        <div id="comic"><img src="https://img.example/comic3.png"></div>
        <a rel="prev" href="/2/">Prev</a>
    </body></html>""",
    "https://comics.example/2/": """<html><body>
        <div id="comic"><img src="https://img.example/comic2.png"></div>
        <a rel="prev" href="/1/">Prev</a>
    </body></html>""",
    "https://comics.example/1/": """<html><body>
        <div id="comic"><p>这一页是特殊内容，没有普通漫画图片。</p></div>
        <a rel="prev" href="#">Prev</a>
    </body></html>""",
}

url = "https://comics.example/3/"
images = []

while True:
    print(f"正在查看：{url}")
    html = PAGES[url]                     # 真项目换成 requests.get(url).text
    soup = BeautifulSoup(html, "html.parser")

    comicElem = soup.select("#comic img")
    if comicElem == []:
        print("这一页没有普通漫画图片，跳过。")
    else:
        images.append(comicElem[0].get("src"))

    prevLink = soup.select('a[rel="prev"]')[0]
    href = prevLink.get("href")
    if href == "#":
        break
    url = urljoin(url, href)

print(f"共找到 {len(images)} 张图片：")
for src in images:
    print(src)
