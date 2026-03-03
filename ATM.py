balance=10000
pin=1234
import time
print("Welcome to canara bank ATM.....!")
print("Insert your card")
choice=int(input())
print("press 1.yes, 2.no")
if choice==1:
    print("Select Language")
    print("press 1.english,2.Kannada,3.telugu")
    choice1=int(input())
    if choice1==1:
        print("enter the pin")
        pin=int(input())
        if pin==pin:
            print("press 1.balance enquiry,2.WithDrawl")
            choice3=int(input())
            if choice3==1:
               print("the available balance is", balance)
            elif choice3==2:
                print("enter the withDrawl amount")
                amt=int(input())
                if amt%100==0:
                    time.sleep(4)
                    if amt<=balance:
                        print("Transaction is Processing")
                        time.sleep(5)
                        print("Collect your amount")
                        time.sleep(5)
                        print("Do you want check the balance?")
                        print("press 1.yes, 2.no")
                        if choice3==1:
                            print("the avaliable balance is", balance-amt)
                            print("thank you vist again")
                        else:
                            print("thank u visit again")
                    else:
                        print("Invalid balance")
                else:
                    print("enter the valid amount")
            else:
                print("select valid option")
        else:
            print("Wrong Pin")
    else:
        print("Select english Only")
else:
    print("Insert the card properly")

