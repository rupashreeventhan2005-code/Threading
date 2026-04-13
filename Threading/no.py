import threading
def print_number():
    for i in range(1,20):
        print(i)
t1=threading.Thread(target=print_number)
t1.start()
t1.join()
print("Thread finished")