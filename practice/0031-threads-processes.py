# 两段小演示：线程让等待不挡路；子进程可以启动另一个程序。
import subprocess
import sys
import threading
import time


def worker(name, delay):
    print(name + ' 开始', flush=True)
    time.sleep(delay)
    print(name + ' 完成', flush=True)


print('== 线程演示 ==', flush=True)
slow = threading.Thread(target=worker, args=('慢任务', 0.3))
fast = threading.Thread(target=worker, args=('快任务', 0.1))
slow.start()
fast.start()
slow.join()
fast.join()
print('两个线程都完成了', flush=True)

print('== 子进程演示 ==', flush=True)
proc = subprocess.Popen(
    [sys.executable, '-c', "import time; time.sleep(0.2); print('子进程完成了')"]
)
first = proc.poll()
code = proc.wait()

print('刚启动时的 poll():', first)
print('退出代码:', code)
print('结束后的 poll():', proc.poll())
