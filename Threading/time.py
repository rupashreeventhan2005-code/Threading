import threading
import time
def task():
    for i in range(3):
        print("Running.....")
        time.sleep(1)
t=threading.Thread(target=task)
t.start()
t.join()