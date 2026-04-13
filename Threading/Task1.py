import threading
def task1():
    print("I am playing cricket")
def task2():
    print("I had done my work")
t1=threading.Thread(target=task1)
t2=threading.Thread(target=task2)
t1.start()
t2.start()
t1.join()
t2.join()
