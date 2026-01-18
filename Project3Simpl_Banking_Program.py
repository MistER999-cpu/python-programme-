 # Banking program 

def show_balance(balance):
    print("**********************")
    print(f"Your balance is currently ${balance:.2f}")
    print("**********************")
def deposite():
    amount = float(input("How much money you wanna diposite :$"))
     
    if amount < 0:
        print("**********************")
        print("Thats not a valid amount !!")
        print("**********************")
        return 0
    else :
        return amount       
    
def withdraw(balance):
    print("**********************")
    amount = float(input("How much money You wanna withdraw :$"))
    print("**********************")
    
    if amount > balance :
        print("You currently dont have that much money !!")
        return 0
    elif amount < 0:
        print("You cant withdraw negative money")
        return 0
    else :
        return amount    
def main():
    balance =0
    is_running =True

    while is_running:
        print("**********************")
        print("***BANKING PROGRAM***")
        print("**********************")
        print("1. Show balance")
        print("2. Deposite")
        print("3. Withdraw")
        print("4. Exit")
        print("**********************")

        choice = input("Enter your choice (1->4) :")
    


        if choice =='1':
            show_balance(balance)
        elif choice =='2':
            balance += deposite(balance)
        elif choice =='3':
            balance = balance - withdraw()
        elif choice =='4':
            is_running = False
        else :
            print("This is not a valide choice!!")       


    print("Thank you have a nice day ") 

if __name__=='__main__':
    main()                              


        

        