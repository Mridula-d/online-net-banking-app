#operations 
operations = ( #never change so inside the tuple 
    "1. Balance\n",
    "2. Withdraw\n",
    "3. Deposit\n",
    "4. Transfer\n",
    "5. History\n",
    "6. Logout"
) 

#accounts_table
accounts ={
    12345:"6789",
    988556:"7208"
           }
#user_details table =
user_details ={
    12345: ["mridula",1000,"d.mridula2004@gmail.com"],
    988556:["lallu",2000,"lalitsidvi2004@gmail.com"]
} 

#loginfunction

def login(user_name:int,password:str): # logic function 
    print("Hi i am login page ")
    #checking if the useer is present in accounts table or not 
    if user_name in accounts:
        if accounts[user_name]==password:
            print("HURRAYY.....SUCCESSFULLY LOGGINED TO ONLINE NETBANKING !!! ")
            return True
        else:
            print("SHHH....WRONG PASSWORD !! CHECK UR CREDINTINALS ")
    else:
        print("LOGIN NOT FOUND ")
    return False 

    pass  

#operation functions 
#balance function 
def balance(user_name:int):
    print("Hi i am balance page ")
    if user_name in user_details: # checking if user is present in table or not 
        amount=user_details[user_name][1]
        print(f"current balance is {amount}")
    else: # if user is not present in the users table 
        print("user not found ")



    #as we are not writing any kind of logic it give error so to overcome it we use pass
    pass  # this pass is used to over come the errors 

#withdraw function 
def withdraw(user_name:int,withdraw_amount):
    print("Hi i am withdraw page ")
    if user_name in user_details: # checking if user is present in table or not 
        amount=user_details[user_name][1]
        if withdraw_amount<=amount: # condition to check the withdraw amount 
            user_details[user_name][1] -=withdraw_amount # udating the amount of the withdrawal 
            print(f"Sucessfull withdraw amount {withdraw_amount}")
            print(f"Cureent balance is{user_details[user_name][1]}")
        else:
            print("Insufficent amount in your account")   
    else: # if user is not present in the users table 
        print("user not found ")
    pass

#deposite function 

def deposite(user_name:int , deposite_amount:int):
    print("Hi i am deposite page ")
    if user_name in user_details: # checking if user is present in table or not 
        user_details[user_name][1] +=deposite_amount
        print(f"cureent balance is {user_details[user_name][1]}")
    else: # if user is not present in the users table 
        print("user not found ")

   
    pass

#transfer no 

def transfer(user_name:int,to_account: int ,transfer_amount:int):
    print("Hi i am transfer page ")
    if user_name in user_details: # checking if user is present in table or not 
        if to_account in user_details:
            amount=user_details[user_name][1]
            if transfer_amount<=amount: # condition to check the withdraw amount 
                user_details[user_name][1] -= transfer_amount # udating the amount of the withdrawal 
                user_details[to_account][1] += transfer_amount
                print(f"Sucessfull withdraw amount {transfer_amount}")
                print(f"Cureent balance is{user_details[user_name][1]}")
            else:
                print("Insufficent amount in your account")   
        else:
            print(f"{to_account}user not found ")

    else: # if user is not present in the users table 
        print(f"{user_name}user not found ")

    pass

#mini statemet function 

def history(user_name:int):
    print("Development under process ")
    pass

#logout

def log_out():
    print("Hi i am logout page ")
    print("USER SUCESSFULLY LOGGED OUT !!!!.......")
    exit() # used to exit the application 
    pass








# main function
if __name__=="__main__":
    print("Welcome to our premium net banking app::")
    account = int(input("please enter your account number:: "))

    password = input("Please enter password :")

    if login(user_name=account,password=password): #keyword arguments 
        while True:

            print(*operations)
            choice=int(input("please slect your operation::"))

            if choice ==1:
                balance(user_name=account)

            elif choice ==2:
                amount=int(input("Please enter your with draw amount:"))
                withdraw(user_name=account,withdraw_amount=amount)

            elif choice==3:
                amount=int(input("Please enter your deposite amount:"))
                deposite(user_name=account,deposite_amount=amount)

            elif choice==4:
                reciver_account = int(input("please enter your reciver account number:"))
                amount=int(input("Please enter your transfer amount:"))
                transfer(user_name=account,to_account=reciver_account,transfer_amount=amount)

            elif choice==5:
                history(user_name=account)

            elif choice==6:
                log_out()
            else:
                print("Please enter any number between 1-6")
            
    




