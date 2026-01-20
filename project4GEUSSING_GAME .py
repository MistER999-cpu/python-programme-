import random

print("--------------------")
print("---GEUSSING GAME---")
print("--------------------")

range = int(input("Enter the range thet You wanna play at :"))

secret_number = random.randint(0, range )
guess = 0

while guess != secret_number :
    guess = int(input("Enter a number 0->9 :"))

    if guess < secret_number :
        print("UP")
    elif guess > secret_number :
        print("DOWN")    


print("U got it")