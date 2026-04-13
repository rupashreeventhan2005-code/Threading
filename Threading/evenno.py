import threading
def check_even(n):
    if n%2==0:
        print("Even no.")
num=int(input("Enter a number:"))
t1=threading.Thread(target=check_even,args=(num,))
t1.start()
t1.join()