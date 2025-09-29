import threading
import time

def func(second):
    print(f"print successfully {second}")
    time.sleep(second)
time1 = time.perf_counter()

# func(4)
# func(5)
# func(1)
# time2 = time.perf_counter()
# print(time2 - time1)

time1 = time.perf_counter()
t1 = threading.Thread(target = func, args = [4])
t2 = threading.Thread(target = func, args = [5])
t3 = threading.Thread(target = func, args = [6])
t1.start()
t2.start()
t3.start()
time2 = time.perf_counter()
print(time2 - time1)
