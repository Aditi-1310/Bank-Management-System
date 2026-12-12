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
                data = json.loads(fs.read())      ##json ka data covert in python and copy 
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
