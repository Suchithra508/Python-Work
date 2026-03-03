class Fan:
    def __init__(self):
        self.brand="Usha"
        self.cost=1500
        self.color="Brown"
        self.wings=3
    def on(self):
        print("Fan is on")
    def rotate(self):
        print("Fan is rotating")
    def off(self):
        print("Fan is off")
f1=Fan()
print(f1.brand)
print(f1.cost)
print(f1.color)
print(f1.wings)
f1.on()
f1.rotate()
f1.off()

class Heroine:
    def __init__(self):
        self.name="Radhika"
        self.age=40
        self.numOfMovies=15
    def act(self):
        print("Radhika is a good actress")
h1=Heroine()
print(h1.name)
print(h1.age)
print(h1.numOfMovies)
h1.act()

class Hero:
    def __init__(self):
        self.name="Yash"
        self.age=40
        self.numOfMovies=15
    def act(self):
        print("Yash is a good actor")
h1=Hero()
print(h1.name)
print(h1.age)
print(h1.numOfMovies)
h1.act()
h1.movies="KGF"
print(h1.movies)
h1.age=41
print(h1.age)
del h1.numOfMovies
print(h1.numOfMovies)

class car:
    def __init__(self):
        self.brand="BMW"
        self.color=("Black")
    def start(self):
        print("Car is started")
        print(self.color)
        print(self)
c1=car()
print(c1.brand)
print(c1.color)
c1.start()
print(c1)

a=10
b=20
c=30
d=40
print(a)
print(b)
print(c)
print(d)

a=10
b=10
c=10
d=20
print(a)
print(id(a))
print(id(b))
print(id(c))
print(id(d))
a=10
print(a)
print(type(a))
b=10.2
print(b)
print(type(b))
c="Suchi"
print(c)
print(type(c))

a=int(input("Enter a number:"))
b=int(input("Enter another number:"))
c=a+b
print(c)

a=int(input("Enter the number:"))
b=int(input("Enter the number:"))
if a>b:
    print("a is greater than b")
elif a<b:
    print("a is lesser than b")
else:
    print("Both are equal")

for i in 1,2,3,4:
    print(i)
for i in "Rahul":
    print(i)
for i in "Suchi","Vidya":
    print(i)

for i in range(100):
    print(i)
for i in range(0,100):
    print(i)
for i in range(1,100,2):
    print(i)
for i in range(2,100,2):
    print(i)
class Student:
    def __init__(self,name,usn,age):
        self.sname=name
        self.susn=usn
        self.sage=age
s1=Student("Suchi",20,22)
s2=Student("Vidya",57,22)
print(s1.sname)
print(s1.susn)
print(s1.sage)
