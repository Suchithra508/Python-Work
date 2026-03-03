class Calculator:
    def __init__(self):
        self.color="black"
        self.brand="casio"
    def add(self):
        a=10
        b=20
        c=a+b
        return c
c1=Calculator()
print(c1.color)
print(c1.brand)
res=c1.add()
print(res)

class Calculator:
    def __init__(self):
        self.color="black"
        self.brand="casio"
    def add(self,a,b):
        a=10
        b=20
        c=a+b
        print(c)
c1=Calculator()
print(c1.color)
print(c1.brand)
x=10
y=20
c1.add(x,y)

class Calculator:
    def __init__(self):
        self.color="black"
        self.brand="casio"
    def add(self,a,b):
        a=10
        b=20
        c=a+b
        return c
c1=Calculator()
print(c1.color)
print(c1.brand)
x=10
y=20
res=c1.add(x,y)
print(res)
