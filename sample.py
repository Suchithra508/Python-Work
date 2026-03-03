class Fan:
    def __init__(self):
        self.brand="Usha"
        self.color="White"
        self.cost=1500
        self.wings=3
    def on(self):
        print("Fan is on")
    def rotate(self):
        print("Fan is rotating")
    def off(self):
        print("Fan is off")
f1=Fan()
print(f1.brand)
print(f1.color)
print(f1.cost)
print(f1.wings)
f1.on()
f1.rotate()
f1.off()

class Hero:
    def __init__(self):
        self.name="Yash"
        self.age=39
        self.numOfMovies=20
    def act(self):
        print("Yash is good actor")
h1=Hero()
print(h1.name)
print(h1.age)
print(h1.numOfMovies)
h1.act()

h1.movie="kirathaka"
print(h1.movie)
h1.age=40
print(h1.age)
del h1.numOfMovies
print(h1.numOfMovies)
class car:
    def __init__(self):
        self.brand="TATA"
        self.cost=125000
        self.color="white"
    def start(self):
        print("Car is Starting")
        print(self.color)
        print(self)
c1=car()
print(c1.brand)
print(c1.cost)
print(c1.color)
c1.start()
print(c1)

a=10
b=10
c=30
d=40
e=a+b+c+d
print(e)
a=10
b=20
c=20
print(a)
print(id(a))
print(id(b))
print(id(c))

a=int(input("Enter the number"))
b=int(input("Enter the number"))
c=a+b
print(c)

a=int(input("Enter the number"))
b=int(input("Enter the number"))
if a>b:
    print("a is greater")
elif a<b:
    print("b is greater")
else:
    print("Both are equal")
for i in range(100):
    print(i)
for i in range(1,100):
    print(i)
for i in range(1,100,2):
    print(i)
for i in range(2,100,2):
    print(i)
for i in "Rahul","Ramya":
    print(i)
i=0
while i<=2:
    print(i)
    i=i+1
class student:
    def __init__(self,name,usn,age):
        self.sname=name
        self.susn=usn
        self.sage=age
s1=student("suchi",50,22)
s2=student("vidya",57,22)
print(s1.sname)
print(s2.susn)
