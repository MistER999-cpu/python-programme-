# validate user input 
# 1. username is no more then 12 characters 
# 2. username must not contain spaces
# 3. username must not containe digits

name = input("Enter your username :")

condition1 = len(name)
condition2 = name.find(" ")
condition3 = name.isalpha()

if len(name) > 12 :
    print("Your user name must contain at most 12 characters")
    exit()
elif not name.find(" ") == -1 :
    print("Your user name must not contain eny spaces")
    exit()
elif not name.isalpha()  :
    print("Your user name must not contain eny digits")
    exit()
else :
    print(f"Welcom {name}")    