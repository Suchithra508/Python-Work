from tabnanny import check

print("Welcome to Canara Bank ATM")
print("Insert the Card")
if 1:
    print("Card is properly inserted")
else :
    print("Card is not properly inserted")
pin=int(input("Enter your PIN:"))
if pin==4745:
    print("Pin is correct")
else :
    print("Pin is not correct")
language=int(input("Select the language:"))
if language==1:
    print("English")
elif language==2:
    print("Kannada")
else:
    print("French")
account=int(input("About the account:"))
if account==1:
    print("Balance 7000")
else:
    withdraw=int(input("Enter the withdraw amount:"))
balance=int(input("Do you want to check balance?(y/n):"))
if balance==1:
    print("Balance 7000")
else:
    print("Thank you visit again")






