# Python 自动化课堂

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)

零基础也能跟上的中文 Python 自动化互动课。**37 节独立 HTML 课**，从表达式、循环和函数出发，一路走到文件、网页、办公文档、邮件、图像与 GUI 自动化。

**在线学习：[https://soyou19.github.io/Python-study/](https://soyou19.github.io/Python-study/)**

![Python 自动化课堂课程总览](assets/preview-home.png)

> 这是一个独立编写的非官方学习项目，依据 Al Sweigart 的 *Automate the Boring Stuff with Python*（第 1 版）及其中文版的主题组织课程。仓库**不包含原书 PDF 或提取文本**，也未获原作者或出版社授权、背书。详见 [NOTICE.md](NOTICE.md)。

## 怎么开始

1. **在线学习**：将本仓库部署到 GitHub Pages 后，访问 Pages 地址即可；根目录的 [index.html](index.html) 会带你进入[课程总览](reference/book-map.html)。
2. **本地阅读**：下载或克隆仓库后，直接用浏览器打开根目录的 `index.html`。所有课程都是静态 HTML，不需要服务器、注册或联网。
3. 每课约 **20–30 分钟**：按顺序学，或从课程总览按兴趣选课。每课有 5 个即时检查和小项目，可以按自己的节奏学习。

可以在仓库目录开一个本地服务器来预览（可选）：

```bash
python -m http.server 8000
# 然后访问 http://localhost:8000/
```

## 课程内容

| 阶段 | 教材章节 | 课程 | 主题 |
|---|---|---|---|
| 01 · 打地基 | 第 1–6 章 | 第 01–15 课 | 表达式、条件循环、函数、列表、字典、字符串 |
| 02 · 文本与文件 | 第 7–10 章 | 第 16–22 课 | 正则、文件读写、组织文件、调试 |
| 03 · 办公自动化 | 第 11–14 章 | 第 23–29 课 | Web 抓取、Selenium、Excel、PDF/Word、CSV/JSON |
| 04 · 时间、图像与界面 | 第 15–18 章 | 第 30–37 课 | 时间与调度、邮件与短信、Pillow、PyAutoGUI |

- **37 节课**，每课一个可独立打开的 HTML 页面；包含 185 个即时检查（选择题与填写题），答错会提示、答对会点亮，并保存进度到浏览器 `localStorage`。
- **8 份速查页**：Python 基础、条件、循环、函数、数据结构与字符串、正则/文件/调试、网页与办公、时间/通信/图像/GUI。
- **60 多个 Python 示例**：全部在 `practice/`，含 Excel、PDF、Word、CSV、图片等示例数据，部分示例会生成本地输出文件。
- 支持打印（带参考答案与解释）、手机宽度和键盘操作。无账号、无后端、无分析追踪。

课程入口：[reference/book-map.html](reference/book-map.html)。

## 目录结构

```text
index.html                  首页（跳转到课程总览）
lessons/                    37 节课的 HTML 页面
reference/                  课程总览 + 8 份速查
assets/                     共享样式、交互脚本、预览图
practice/                   可运行示例、练习素材和示例输出
scripts/check-site.mjs      零依赖的站点自检脚本
LICENSE                     MITNC-1.0：MIT + NO CLAUDE License
NOTICE.md                   来源、版权与免责声明
```

## 运行练习代码

- 推荐 **Python 3.12 或更新版本**；浏览器建议使用较新的 Chrome、Edge 或 Firefox。
- 前几课的内容只需标准库。后面的课程会用到第三方的包，例如 `requests`、`beautifulsoup4`、`openpyxl`、`pypdf`、`python-docx`、`Pillow`、`pyautogui`、`twilio` 等。对应课会说明要安装什么；请先读课内说明，再决定是否安装。
- 会发送邮件/短信、操作真实文件或控制鼠标键盘的示例，请先在临时目录或测试环境理解安全边界。没有配置账号、密钥或真实设备时，课内也提供离线演练或干跑版本；对应课的“未实测”提示请保留。

## 自检

仓库带有一个不依赖第三方包的静态检查脚本（需要 Node.js 18+）：

```bash
node scripts/check-site.mjs
```

它会检查 37 个课程文件、每课 5 个练习、HTML id 与本地链接、前后课导航，以及课程总览是否包含全部课程。

## 来源、许可与致谢

- 主要参考：Al Sweigart, *Automate the Boring Stuff with Python*, 1st Edition（No Starch Press, 2015）；中文版：Al Sweigart 著、王海鹏译、人民邮电出版社，2016 年。
- 官方免费的英文第 1 版网页：[automatetheboringstuff.com/1e](https://automatetheboringstuff.com/1e/)。各课正文也附了对应官方章节或 Python 官方文档的链接。
- 本仓库的原创代码、课程文字、练习题、速查整理与页面设计统一采用 [MITNC-1.0（MIT + NO CLAUDE License）](LICENSE)。它允许任何个人或组织免费使用、复制、修改、合并、发布、分发、再许可和销售本作品，但明确排除 Anthropic, PBC 及其关联方、代表其行事的人员和自动化系统；再分发或衍生作品必须保留同样的排除条款与版权声明。
- MITNC-1.0 是自定义的 **source-available** 许可证，不是 OSI 认可的开源许可；GitHub 会将本仓库识别为 Other。许可证正文采用自 [soyou19/mitnc](https://github.com/soyou19/mitnc) 的 MITNC-1.0 模板，版权行改为本项目。
- 该许可只覆盖本项目作者可主张权利的原创部分，**不覆盖原书或其译文**。若你计划商业发行或大规模改编，请先确认上游权利。发现归属或引用问题请开 Issue 联系。

如果这套课对你有帮助，欢迎 star、提 Issue 或 PR 来改进它。
