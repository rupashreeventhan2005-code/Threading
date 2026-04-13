import threading
def numbers():
    for i in range(1,5):
        print("Number:",i)
def letters():
    for ch in ['A','B','C','D','E']:
        print("Letter:",ch)
t1=threading.Thread(target=numbers)
t2=threading.Thread(target=letters)
t1.start()
t2.start()
t1.join()
t2.join()
print("Both threads completed")
