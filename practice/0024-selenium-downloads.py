"""第 24 课示例：用 Selenium 4 打开页面、填写表单、点击并读回结果。

准备：
    pip install selenium
    并确保电脑上装有 Chrome 或 Firefox 浏览器。

运行：
    python 0024-selenium-downloads.py

说明：
    需要联网打开 Selenium 官方的演示表单页，页面上的文字由网页决定。
    若没有 Chrome，把 webdriver.Chrome() 换成 webdriver.Firefox()。
"""

from selenium import webdriver
from selenium.webdriver.common.by import By


def main():
    browser = webdriver.Chrome()
    try:
        browser.get("https://www.selenium.dev/selenium/web/web-form.html")

        text_box = browser.find_element(By.NAME, "my-text")
        text_box.send_keys("Python 自动化")

        submit_button = browser.find_element(By.CSS_SELECTOR, "button")
        submit_button.click()

        message = browser.find_element(By.ID, "message")
        print("页面消息：" + message.text)
    finally:
        browser.quit()


if __name__ == "__main__":
    main()
