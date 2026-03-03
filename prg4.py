class Hero:
    def __init__(self):
        self.name="Yash"
        self.age=45
        self.numOfMovies=20

    def act(self):
        print("Yash is Toxic")
h1=Hero()
print(h1.name)
print(h1.age)
print(h1.numOfMovies)
h1.act()
h1.Movie="KGF"
print(h1.Movie)
h1.age=47
print(h1.age)
del h1.numOfMovies
print(h1.numOfMovies)