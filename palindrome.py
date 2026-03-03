str=input("enter a string")
rev=""
for i in str:
    rev=i+rev
if str==rev:
    print("is a palindrome")
else:
    print("is not a palindrome")

str=input("Enter the string")
print(str)
if str.isalpha():
    print("String is alpha")
elif str.isdigit():
    print("String is digit")
elif str.isalnum():
    print("string is contains both")
else:
    print("Other characters")
