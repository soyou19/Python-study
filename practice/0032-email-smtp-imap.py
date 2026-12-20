"""第 32 课 · 会费提醒（离线演练版）

用列表模拟会费表：不需要邮箱账号，不会连接 SMTP，也不会真的发送邮件。
"""

from email.message import EmailMessage

# 第一行是表头，最后一列是最新月份；paid 表示“已交”，空白表示“未交”。
rows = [
    ["姓名", "邮箱", "1月", "2月", "3月"],
    ["小明", "xiaoming@example.com", "paid", "paid", "paid"],
    ["小红", "xiaohong@example.com", "paid", "paid", ""],
    ["小刚", "xiaogang@example.com", "paid", "", "paid"],
    ["小美", "xiaomei@example.com", "", "paid", ""],
]

# 第 1 步：找出最新月份和没有交费的人。
last_col = len(rows[0]) - 1
latest_month = rows[0][last_col]
unpaid_members = {}
for row in rows[1:]:
    if row[last_col] != "paid":
        unpaid_members[row[0]] = row[1]

print("最新月份：", latest_month)
print("未交费：", list(unpaid_members))

# 第 2 步：为每位未交费的人生成一封专属邮件。
outbox = []
sender = "club@example.com"
for name, email in unpaid_members.items():
    mail = EmailMessage()
    mail["Subject"] = latest_month + "会费提醒"
    mail["From"] = sender
    mail["To"] = email
    mail.set_content(
        name + "，你好：\n记录显示你还没有缴纳 " + latest_month + " 的会费，请尽快补交。谢谢。"
    )
    outbox.append(mail)
    print("准备提醒：", name, "<" + email + ">")

print("模拟发件箱：", len(outbox), "封（没有连接 SMTP，也没有真的发送）")
