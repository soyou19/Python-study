"""第 24 课项目骨架：Selenium 找图片，requests 下载。

注意：这是骨架。SEARCH_URL 和 IMAGE_SELECTOR 只是占位，必须换成
你实际打开并用开发者工具确认过的网址和 CSS 选择器，才能找到图片。

准备：pip install selenium requests
运行前请先确认本机装有 Chrome。
"""

import os

import requests
from selenium import webdriver
from selenium.webdriver.common.by import By

SEARCH_URL = "https://example.com/search?q=cat"   # 占位：换成实际网址
IMAGE_SELECTOR = "img.result"                    # 占位：换成实际选择器


def main():
    browser = webdriver.Chrome()
    try:
        browser.get(SEARCH_URL)
        images = browser.find_elements(By.CSS_SELECTOR, IMAGE_SELECTOR)
        print(f"找到 {len(images)} 张图片")

        os.makedirs("photos", exist_ok=True)
        for img in images[:5]:
            src = img.get_attribute("src")
            if not src or src.startswith("data:"):
                continue
            res = requests.get(src, timeout=20)
            res.raise_for_status()
            name = os.path.basename(src.split("?")[0]) or "image.jpg"
            with open(os.path.join("photos", name), "wb") as f:
                for chunk in res.iter_content(100000):
                    f.write(chunk)
            print("已保存", name)
    finally:
        browser.quit()


if __name__ == "__main__":
    main()
