class Car:
    def __init__(self):
        self.brand="TATA"
        self.color="Black"
    def  start(self):
        print("car is started")
        print(self.color)
        print(self)
c1=Car()
print(c1.brand)
print(c1.color)
c1.start()
print(c1)