# conditional statements - code instructions that have difrent outcomes based on inputted data.
#input --> condition -->

# conditional statement syntax
# if keyword - controls the condition we want to satisfy.

#elif keyword - our default outcome. the thing that happens when our conditions are not satified

#else keyword - Our default outcome. the thing that happenes when our conditions are not satisfied



















def permitCheck(age):
    if age >= 16:
        print("congrats you can start to get your permit")
    else:
        print ("sorry you not old enough")





def postiveNegativecheck(number):
    if number >= 0:
        print('your number is postive')
    else:
        print ('your number is neagtive')






def gradescore(grade):
    if grade >=90:
        print('you have an A')
    elif grade >= 80:
        print('you have a B')
    elif grade >= 70:
        print('you have a C')
    elif grade <= 60:
        print('you are failing')

gradescore(40)






















