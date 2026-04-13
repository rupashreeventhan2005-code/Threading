import threading
import time
def fast():
    for i in range(3):
        print("Fast Thread")
        time.sleep(1)
def slow():
    for i in range(3):
        print("Slow Thread")
        time.sleep(2)
t1=threading.Thread(target=fast)
t2=threading.Thread(target=slow)
t1.start()
t1.join()
t2.start()
t2.join()