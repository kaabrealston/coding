def numberLoop():
    numberInput = input("Enter a number:  ")
    
    while numberInput != 'quit':
        print(numberInput)
        numberList = []
        numberList.append(numberInput)
        print(numberList)
        numberInput = input("Enter a number:")
        print('code is working')
    else:
        print("you have exited the loop")
print()

numberLoop()


#i=1
#while i < 10:
#    print(i)
 #   print("beginning of the story")
 #   x= input ("type something")    
 #    print('middle of the story')
   # y= input ("type something else")
    #print('end of the story')   
    #z= input ("write one more thing")
    #1+=1
    #print(i)

def numberListLoop():
    numberInput = input("Enter a number:  ")
    usernumber = []
    while numberInput != 'quit':
    #newnumber = int(numberInput)
    #newnumber.appened(newnumber)  
    #print(newnumber)
    #usernumber = input("Enter a new number:")








# Activity 2def calculate():
     GivenNumbers = input
     usernumbers = input('enter the beggining number')
     GivenNumbers = int(usernumbers)




#def guessingnumbergame():
#    secret_number = random(1, 100)
 #   while True:
 #       if
  #          user_guess = int(input("Guess a number between 1 and 100: "))
   #     elif user_guess < secret_number:
    #            print("Too low!")
    #    elif user_guess > secret_number:
     #           print("Too high!")
      #  else:
       #         print("Congratulations! You guessed the number!")
        #        break
         #       print("Please enter a valid integer.")




def guessingnumbergame():
    correctNumber = 95
    userGuess = int(input("what is your number guess?"))
    while userGuess != correctNumber:
             if userGuess < correctNumber:
                print("your guess is too low")
             elif userGuess > correctNumber:
                print("your guess is too high")
                userGuess = int(input("please guess a number! "))
    else:
        print("congratulations you guessed the correct number!")


guessingnumbergame()






































