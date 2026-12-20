# 第 19 课：随机测验卷（迷你版）
# 运行方式：python practice/0019-file-projects.py
# 为 3 份试卷各出 6 道“某省的省会是哪里？”题，并把答案另存。

import os
import random

capitals = {
    '浙江': '杭州', '江苏': '南京', '安徽': '合肥',
    '福建': '福州', '江西': '南昌', '山东': '济南',
}

base = os.path.dirname(os.path.abspath(__file__))
out_dir = os.path.join(base, '0019_quiz_output')
os.makedirs(out_dir, exist_ok=True)

for quiz_num in range(3):
    number = quiz_num + 1
    quiz_file = open(os.path.join(out_dir, 'quiz' + str(number) + '.txt'), 'w', encoding='utf-8')
    key_file = open(os.path.join(out_dir, 'quiz_answers' + str(number) + '.txt'), 'w', encoding='utf-8')

    quiz_file.write('姓名：________  日期：________\n')
    quiz_file.write('地理小测 · 第 ' + str(number) + ' 份\n\n')

    provinces = list(capitals.keys())
    random.shuffle(provinces)

    for question_num in range(len(provinces)):
        province = provinces[question_num]
        correct_answer = capitals[province]

        wrong_answers = list(capitals.values())
        del wrong_answers[wrong_answers.index(correct_answer)]
        answer_options = random.sample(wrong_answers, 3) + [correct_answer]
        random.shuffle(answer_options)

        quiz_file.write(str(question_num + 1) + '. ' + province + '的省会是？\n')
        for i in range(4):
            quiz_file.write('    ' + 'ABCD'[i] + '. ' + answer_options[i] + '\n')
        quiz_file.write('\n')

        letter = 'ABCD'[answer_options.index(correct_answer)]
        key_file.write(str(question_num + 1) + '. ' + letter + '\n')

    quiz_file.close()
    key_file.close()

print('已生成 3 份试卷和 3 份答案。')
print('文件：', sorted(os.listdir(out_dir)))
print()
print('--- 第 1 份试卷的第一题 ---')
with open(os.path.join(out_dir, 'quiz1.txt'), encoding='utf-8') as f:
    lines = f.readlines()
print(''.join(lines[3:8]), end='')
print('--- 第 1 份答案的前 3 题 ---')
with open(os.path.join(out_dir, 'quiz_answers1.txt'), encoding='utf-8') as f:
    print(''.join(f.readlines()[:3]), end='')
