#use the sdlc steps we learned to build an simple calculator app.
#step 1
# i would need to create a function that can add subtract mutiple or divide.
# then i would need to make sure that the fuction takes the user inputs and adds them or subtracts them
# maybe even divide or mutiple them as if the user was using an actual calculator.



# step 2 answer:



def calculatorApp():
    print("welcome to the simple calculator app")
    print("what operation would you like to perform?")
    print("1. addition")
    print("2. subtraction")
    print("3. multiplication")
    print("4. division")
    operation = input("enter the number of the operation you would like to perform: ")
    num1 = float(input("enter the first number:"))
    num2 = float(input("enter the second number:"))
    if operation == "1":
        result = num1 + num2
        print(f"the result of {num1} + {num2} is {result}")
    elif operation == "2":
        result = num1 - num2
        print(f"the result of {num1} - {num2} is {result}")
    elif operation == "3":
        result = num1 * num2
        print(f"the result of {num1} * {num2} is {result}")
    elif operation == "4":
        if num2 != 0:
            result = num1 / num2
            print(f"the result of {num1} / {num2} is {result}")
        else:
            print("cannot divide by zero")
    else:
        print("invalid operation")
calculatorApp()