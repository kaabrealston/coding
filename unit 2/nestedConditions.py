# Nested conditions = A conditional statement that has other conditinal statements whithin it. 
# Condition inside of conditions

def sandwichStore():
    print( "welcome to ace's sandwhich emporium. What would yu like?")
    selection = input("please selectyour main food item?" )
    print ("1. meatball sandwich")
    print ("2. turkey sandwhich")
    print ("3. honey turkey sandwhich")
    print ("4. buffalo chicken")
    print ("5. suprise me (mysetry sandwhich)")
    selection = int(input("please select your main food item. " ))
    
    if selection == 1:
        print("great meatball and fries")
        print ("what sides do you want")
        print ("1. fries")
        print("2. salad ")
        print("3. chips")
        side = int(input())
        if side == 1:
            print("great meatball and fries")
        elif side == 2:
            print("healthy! ,meatball and salad")
        elif side == 3:
            print("nice, meatball and chips")
        else:
            print("sorry dont understandyour side")
            
            
    if selection == 2:
        print(" we are out of the turkey sandwich")

sandwichStore()

def atm():
    balance = 10000
    pin = 2398

    userPin = int(input("please type in your bank pin number: "))
    if (userPin == pin):
        print("welcome. what would you like to do? ")
        print ('1. withdraw money')
        print("2. deposit money")
        print ("3. check you balance")
        selection= int(input("please select an option:"))
        if selection == 1:
            amount = int(input("how much do you want to take "))
            if amount > balance:
                print("overdraft alert")
                print("sorry, you dont have that much in your account")
            else:
                newBalance = balance - amount
                print('your new balance:' + str(newBalance))
        elif selection == 2:
            amount = int(input("how much do you want to deposit?"))
            newBalance = balance + amount
            print("your new balance is:" + str(newBalance))
        elif selection == 3:
            print("your balance is:" + str(balance))
    else:
        print("sorry incorrect. ")
        #atm()
#atm()






# pyhton list = a way to organize data, regardless of data type.

# list syntax - create a varible then assign it to square brackets
# write the data you want in your list in the square brackets
# grocries =['words', 19, 12.3 true, 'new words']

print












