def workSubmission():
    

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


