# 倒计时结束后，启动一个只负责打印消息的 Python 子进程。
# 想播放声音（Windows，且同目录有 alarm.wav）时，可换成课本里的：
#   subprocess.Popen(['start', 'alarm.wav'], shell=True)
import subprocess
import sys
import time

seconds = 3  # 把 3 改成 60，就是课本里的 60 秒倒计时

while seconds > 0:
    print(seconds, end=' ', flush=True)
    time.sleep(1)
    seconds = seconds - 1

print()
print('时间到！', flush=True)
proc = subprocess.Popen([sys.executable, '-c', "print('倒计时结束，启动新任务。')"])
proc.wait()
