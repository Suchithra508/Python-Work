class Farmer:
    def __init__(self,p,t,r):
        self.principle=p
        self.time=t
        self.rate=r
    def loan(self):
        si=(self.principle*self.time*self.rate)/100
        print(si)
f1=Farmer(200000,3,2.5)
f2=Farmer(500000,5,2.5)
f1.loan()
f2.loan()