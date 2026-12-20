"""第 24 课实践项目（教材 §11.11.4）：链接验证。

用法：
    python 0024-link-checker.py 页面网址

下载这个页面上的所有链接，把返回 404 的页面标为“坏链接”。
只适合检查你有权访问的页面；请控制请求频率。
"""

import sys
from urllib.parse import urljoin

import bs4
import requests


def find_bad_links(page_url):
    res = requests.get(page_url, timeout=10)
    res.raise_for_status()
    soup = bs4.BeautifulSoup(res.text, "html.parser")

    links = soup.select("a[href]")
    print(f"找到 {len(links)} 个链接")
    bad = []
    for link in links:
        href = link.get("href")
        if href.startswith(("mailto:", "javascript:", "#")):
            continue
        url = urljoin(page_url, href)
        try:
            r = requests.get(url, timeout=10)
        except requests.RequestException as exc:
            print(f"打不开：{url}（{type(exc).__name__}）")
            continue
        if r.status_code == 404:
            print(f"坏链接（404）：{url}")
            bad.append(url)
    return bad


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("用法：python 0024-link-checker.py 页面网址")
    find_bad_links(sys.argv[1])
