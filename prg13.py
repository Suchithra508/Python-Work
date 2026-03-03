class chair:
    def __init__(self):
        self.brand="Havell"
        self.color="Brown"
    def rotate(self):
        self.cost=700
        print(self.cost)
c1=chair()
print(c1.brand)
print(c1.color)
# print(c1.cost)
c1.rotate()
print(c1.cost)