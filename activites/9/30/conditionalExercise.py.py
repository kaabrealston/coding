# Question 1

def votingAgeCheck(age):
    if age >= 18:
        print("congrats you can start to vote")
    else:
        print ("sorry you not old enough")

#votingAgeCheck(87)


# Question 3

def movieticket():
    age = int(input("how old are you?"))
    if age <=13:
        print('your ricket is $10.00')
    elif age >= 14 and age <25:
        print ("your ticcket is $15.00")
    elif age >= 25 and age < 55:
        print ('your ticket is $20.00')
    else:
        print ('your ticket is $10.00')



# Question 2

def maxNumber():
    a = input ("please enter your first number: ")
    b = input ("please enter your second number: ")
    c = input ("please enter your third number: ")
    hinumber = max(a,b,c)
    print(hinumber)

maxNumber












    




