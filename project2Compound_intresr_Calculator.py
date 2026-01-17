# Compound intresr Calculator 

principal = 0
rate = 0
time = 0

while principal <= 0 :
    principal = float((input("Enter the principale amount :")))
    if principal <= 0 :
        print("The principal cant be less or equal to 0!!")

while rate <= 0 :
    rate = float((input("Enter the intrest rate :")))
    if rate <= 0 :
        print("the intrest rate cant be less or equal to 0!!")
                
while time <= 0 :
    time = int ((input("Enter the time in years:")))
    if time <= 0 :
        print("the amount of years cant be less or equal to 0!!")
                                
total = principal * pow((1 + rate/100), time) 

print(f"Balance after {time} year/s is ${total:.2f}")


