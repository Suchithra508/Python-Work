str="Arju is dancing"
print(str)
str1=str.replace("is","was")
print(str1)
print(str.startswith("Arju"))
print(str.startswith("swamy"))
print(str.endswith("dancing"))

str="Rama"
print(str)
r1,r2,r3,r4=str
print(r1)
print(r2)
print(r3)
print(r4)

name=input("Enter your name:")
print("Hi {}".format(name))