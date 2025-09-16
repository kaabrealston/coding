 # Functions - a function is a set of code instructions for a computer to follow.


# function syntax (rules of how its writen)
# a function have  2 phases: function definition and function call



# phas 1: function defintion
# we are describing the instruction for our custom code.
# we are adding logic to the computers vocbulary
# this does not run - it only give the computer the meaning not the action


def example():
    print('Good Morning') # 1 instruction: print good morning

# phase 2: function call once we have the defintion, we can nows run the instruction by writing the function name.


# we indernt to inform the computer that we are about to write code instructions. if we dont talk, we will get an error.



def example2():
    print('good day')
    a = input('enter a number: ')
    print(a)


def math():
    a = input("please enter a number: ")
    b =30
    print("here is your result! ")
    print(int(a) + b)

# create a functionthat calculates to unique two user inputed numbers

def calculate():
    a = input('please enter a number: ')
    b = input('please  enter another number: ')
    print(int(a) + int(b))
    print(int(a) - int(b))
    print(int(a) * int(b))
    print(int(a) / int(b))
    print(int(a) % int(b))
    print(int(a) ** int(b))
    print(int(a) // int(b))

calculate()






def bnbRefund(accountNumber , refundAmount ): # parameters are placeholders
    print('account number: ' + str(accountNumber))
    print('refund amount: $' + str(refundAmount))

# step 2. Function call (invocation)
bnbRefund(19292929, 3000) #argument are real data























































































































































