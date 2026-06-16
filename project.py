import json
import random
import string
from pathlib import Path

class Bank:
    database="Bank Management System Project/data.json"
    data=[]
    try:
        if Path(database).exists():
            with open(database) as fs:
                data=json.loads(fs.read())
        else:
            print("no such file exists")
    except Exception as err:
        print(f"An Exception occured as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(Bank.data))
    @classmethod
    def __accountgenrate(cls):
        alpha=random.choices(string.ascii_letters,k=3)
        nums=random.choices(string.digits,k=3)
        spchar=random.choices("!@#$%^&*",k=1)
        id=alpha+nums+spchar
        random.shuffle(id)
        return "".join(id)

    def Createaccount(self):
        info={
            "name":input("Tell your Name :-"),
            "age":int(input("Tell your Age :-")),
            "email":input("Tell your email :-"),
            "pin":int(input("Tell your 4 numbers pin :-")),
            "accountNo.":Bank.__accountgenrate(),
            "balance":0
        }
        if info['age'] < 18 or len(str(info['pin']))!=4 :
            print("Sorry!! you cannot your Account")
        else:
            print("account has been created Successfully!!")
            for i in info:
                print(f"{i}:{info[i]}")
            print("Please note down your Account Number")
            Bank.data.append(info)
            Bank.__update()
    
    def depositemoney(self):
        accnumber=input("please tell your Account Number :-")
        pin=int(input("please tell your pin as well :-"))

        userdata=[i for i in Bank.data if i['accountNo.']==accnumber and i['pin']==pin]
        if userdata==False:
            print("sorry no data found")
        else:
            amount=int(input("How much youn want to Deposite : "))
            if amount > 10000 or amount < 0:
                print("sorry the amount is to much,you can deposite below 10000 and above 0")
            else:
                userdata[0]['balance']+=amount
                Bank.__update()
                print("Amount Deposited Successfully")


    def withdrawmoney(self):
        accnumber=input("please tell your Account Number :-")
        pin=int(input("please tell your pin as well :-"))

        userdata=[i for i in Bank.data if i['accountNo.']==accnumber and i['pin']==pin]
        if userdata==False:
            print("sorry no data found")
        else:
            amount=int(input("How much youn want to Withdraw : "))
            if userdata[0]['balance'] < amount:
                print("sorry you do not have that much money")
            else:
                userdata[0]['balance']-=amount
                Bank.__update()
                print("Amount Withdrew Successfully")

    def showdetails(self):
        accnumber=input("please tell your Account Number :-")
        pin=int(input("please tell your pin as well :-"))
        userdata=[i for i in Bank.data if i['accountNo.']==accnumber and i['pin']==pin]
        print("your information are: \n")
        for i in userdata[0]:
            print(f"{i}:{userdata[0][i]}")

    
    def updatedetails(self):
        accnumber=input("please tell your Account Number :-")
        pin=int(input("please tell your pin as well :-"))
        userdata=[i for i in Bank.data if i['accountNo.']==accnumber and i['pin']==pin]

        if userdata==False:
            print("no such user found")
        else:
            print("you cannot change the age,account number,balance ")
            print("Fill the details for change or leave it empty if no change")
            newdata={
                "name":input("Please tell new name or press enter to skip : "),
                "email":input("Please enter your new Email or press enter to skip :"),
                "pin":input("Please enter your new pin or press enter to skip :")
            }
            if newdata["name"]=="":
                newdata["name"]=userdata[0]["name"]
            if newdata["email"]=="":
                newdata["email"]=userdata[0]["email"]
            if newdata["pin"]=="":
                newdata["pin"]=userdata[0]["pin"]

            newdata["age"]=userdata[0]["age"]
            newdata["accountNo."]=userdata[0]["accountNo."]
            newdata["balance"]=userdata[0]["balance"]

            if type(newdata['pin'])==str:
                newdata["pin"]=int(newdata["pin"])

            for i in newdata:
                if newdata[i]==userdata[0][i]:
                    continue
                else:
                    userdata[0][i]=newdata[i]
            
            Bank.__update()
            print("Details updated Successfully!!")
    
    def deleteaccount(self):
        accnumber=input("please tell your Account Number :-")
        pin=int(input("please tell your pin as well :-"))
        userdata=[i for i in Bank.data if i['accountNo.']==accnumber and i['pin']==pin]

        if userdata==False:
            print("sorry no such data exist")
        else:
            check=input("press y if you actually wants to delete the account or press n")

            if check=='n' or check=='N':
                print("bypassed")
            else:
                index=Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("Account Deleted Successfully")
                Bank.__update()

            

user=Bank()
print("Press 1 for Creating an Account ")
print("Press 2 for Deposititing the Money in the Bank ")
print("Press 3 for Withdrawing the Money ")
print("Press 4 for Details ")
print("Press 5 for Updatings the Details ")
print("Press 6 for Deleting your Account")

check=int(input("Tell your Response :"))
if check==1:
    user.Createaccount()
if check==2:
    user.depositemoney()
if check==3:
    user.withdrawmoney()
if check==4:
    user.showdetails()
if check==5:
    user.updatedetails()
if check==6:
    user.deleteaccount()
