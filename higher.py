def fun1():
    print("inside fun1")
def fun2(ptr):
    print("entering fun2")
    ptr()
    print("leaving fun2")
fun1()
fun2(fun1)