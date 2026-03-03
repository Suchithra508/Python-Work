class Mobile:
    def __init__(self):
        self.brand="Nokia"
    def call(self):
        print("Mobile is ringing")
    @staticmethod
    def charge():
        print("Mobile is charging")
    @classmethod
    def hang(cls):
        print("mobile is hanging")
m1=Mobile()
print(m1.brand)
m1.call()
Mobile.charge()
Mobile.hang()