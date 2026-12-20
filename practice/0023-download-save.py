"""第 23 课：下载网页并按块保存到硬盘。

用法：
    python 0023-download-save.py 网址 保存的文件名

例如：
    python 0023-download-save.py https://example.com page.html
"""

import sys

import requests


def save_page(url, filename):
    res = requests.get(url, timeout=10)
    res.raise_for_status()           # 状态码是 4xx/5xx 时抛出异常

    with open(filename, "wb") as f:   # 二进制写入
        for chunk in res.iter_content(100000):
            f.write(chunk)

    print(f"已保存 {filename}")


if __name__ == "__main__":
    save_page(sys.argv[1], sys.argv[2])
