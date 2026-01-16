
print("***Weight Coverter***")

weight = float(input("Enter the weight :"))

if weight < 0 :
   print("Invalide weight")
   exit()
   

choice = input("Enter L(kg->pound) and K(pound->kg) :").strip().upper()

if choice == 'L' :
    reuslt = weight * 2.205 
    print(f"The weight in pounds is {round(reuslt)}lbs")
elif choice == 'K' :
    reuslt = weight * 0.45359237  
    print(f"The weight in kgs is {round(reuslt) }kg")
else :
    print("Your choice is not valide")    
