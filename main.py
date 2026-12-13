import json 
import random
import string
from pathlib import Path 


class Bank:
    database = 'data.json'
    data = []

    try :
        if Path(database).exists():      #if that json file which is in variable databse exists then 
            with open(database) as fs:
                data = json.loads(fs.read())      ##json ka data covert in python and copy to data(dummy)
        else :
            print("no such file exist")

    except Exception as err:
        print(f"an exception occured as {err}")

    @classmethod
    def __update(cls):          #working of update fn ye json file mai write krete jayega data            
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(Bank.data)) 

    @classmethod       #apna class he isko acess kr payega also used private so
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3) 
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$&*",k=1)
        id = alpha + num + spchar
        random.shuffle(id)       #	Takes a sequence and returns the sequence in a random order   
        return "".join(id)      #shuffle ke badd list milti hai usko join krneka



    def createaccount(self):
        info = {
            "name" : input("tell your name: "),
            "age" : int(input("tell your age: ")),
            "email" : input("tell your email: "),
            "pin" : int(input("tell your 4 digit pin: "  )),
            "accountNo." : Bank.__accountgenerate(),
            "balance" : 0
        }
        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("sorry you cannot create account")
        else :
            print("account has been created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
                
            print("please note down your account number")

            Bank.data.append(info)       ##append info in dummy data

            Bank.__update()             ##this update fn json file meh data dalega
    


    def depositmoney(self):       #acc num and correct pin can deposite money
        accnumber = input("please tell your account number: ")
        pin = int(input("please tell your pin : "))

        ##json se phele dummy data me krenge fir usme check krenge correct hai ki nhi
        #whatever update krenge deposite and update balance

        userdata= [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin ]  ##userdata madhe toh user che dtails yenr dictionary madhe pn list chya aat te dic yenr ....ekch dic yenr krn user ek ch asnr na ek acc num cha

        if userdata == False:
            print("sorry no data found")

        else :
            amount = int(input("how much you want to deposite : "))
            if amount > 10000 and amount < 0:
                print("sorry the amount is too much you can deposite below 10000 and above 0")

            else :
                userdata[0]['balance'] += amount
                Bank.__update()
                bal = userdata[0]['balance']
                print(f"Deposited successfully and your balance is {bal}")


    def withdrawmoney(self):
        accnumber = input("please tell your acc number: ")
        pin = int(input("please tell your 4 digit pin : "))

        userdata = [ i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("sorry data not found")

        else:
            amount = int(input("how much amount you want to withdraw: "))
            if amount > userdata[0]['balance'] :
                print("sorry you don't have that much amount")

            else:
                userdata [0]['balance'] -= amount
                Bank.__update()
                bal = userdata [0]['balance']
                print(f"amount withdraw successfully and your balance is {bal}")




    def showdetails(self):
        accnumber = input("please tell your acc number: ")
        pin = int(input("please tell your 4 digit pin : "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
        print("your details are: \n\n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")     ##key value


    def updatedetails(self):
        accnumber = input("please tell your acc number: ")
        pin = int(input("please tell your 4 digit pin : "))
        
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("no such user found")
        
        else:

            print("you cannot change the age, account num, balance")

            print("fill the details for change or leave it empty if no change")

            newdata = {
                "name" : input("please tell new name or press enter to skip : "),
                "email" : input("please tell your new email or press enter to skip :"),
                "pin" : input("please enter new pin or press enter to skip: ")
            }

            if newdata["name"] == "":                   ##if user ne kuch changes hi kiye skip kiya toh pura data bhr dena
                newdata["name"] == userdata[0]['name']
            if newdata["email"] == "":
                newdata["email"] == userdata[0]['email']
            if newdata["pin"] == "":
                newdata["pin"] == userdata[0]['pin']

            newdata['age'] = userdata[0]['age']
            newdata['accountNo.'] = userdata[0]['accountNo.']
            newdata['balance'] = userdata[0]['balance']

            if type(newdata['pin']) == str :
                newdata['pin'] = int(newdata['pin'])

            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]

            Bank.__update()
            print("details updated successfully")



    def delete(self):
        accnumber = input("please tell your acc number: ")
        pin = int(input("please tell your 4 digit pin : "))
                
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("sorry no such data exists")
        else :
            check = input("press Y if want to delete otherwise N:  ")

            if check == "N" or check == 'n':
                print("bypassed")
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                Bank.__update()



            
user = Bank()     ##object 

print("press 1 for creating an account")
print("press 2 for depositing money in the bank")
print("press 3 for withdrawing money")
print("press 4 for details")
print("press 5 for updating the details")
print("press 6 for deleting your account")

check = int(input("tell your response :- "))

if check == 1:
    user.createaccount()

if check == 2:
    user.depositmoney()

if check == 3:
    user.withdrawmoney()

if check == 4:
    user.showdetails()

if check == 5:
    user.updatedetails()

if check == 6:
    user.delete()