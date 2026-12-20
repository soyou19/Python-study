# 超级秒表：按回车开始，之后每按一次回车记一圈，按 Ctrl-C 结束。
import time

print('按回车开始；之后每按一次回车记一圈；按 Ctrl-C 结束。')
input()

start = time.time()
last = start
lap = 1

try:
    while True:
        input()
        now = time.time()
        lap_time = round(now - last, 2)
        total_time = round(now - start, 2)
        print('Lap #' + str(lap) + ': ' + str(total_time) + ' (' + str(lap_time) + ')')
        lap = lap + 1
        last = now
except (KeyboardInterrupt, EOFError):
    print()
    print('Done.')
