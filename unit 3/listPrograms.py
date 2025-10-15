


#FoodItemList = ['apples','bannanas','oranges','bread',]

#FoodItemList.insert(2,'grapes')
#FoodItemList.remove('oranges')
#print(FoodItemList[0])
#print(FoodItemList[3])


# below is the day 2 activity
def  PlatterPalace():
    print( "welcome to ace's Plater Palace. What would you like?")
    print ("1. morning")
    print ("2. afternoon")
    print ("3. evening")
    selection = input("choose your time of day ?" )
    selection = int(input("please select your food item. " ))
    
    if selection == 1:
        print ("1. pancake platter")
        print("2. french toast platter ")
        print("3. breakfest sandwhich")
        print("GoodMorning what do you want from are start of the day menu")
       
        food = int(input())
        if food == 1:
            print("good choice pancake platter")
        elif food == 2:
            print("good choice french toast platter")
        elif food == 3:
            print("breafest sandwhich good idea")
        else:
            print("sorry dont understand your order")
            
            
    if selection == 2:
        print ("1. chesse steak platter")
        print("2. chesseburger platter ")
        print("3. chicken nugget platter")
        
        print("GoodAfternoon what do you want from the lunch menu")
        
        food = int(input())
        if food == 1:
            print("good choice cheese steak platter")
        elif food == 2:
            print("good choice cheese burger platter")
        elif food == 3:
            print("chicken nugget plater good idea")
        else:
            print("sorry dont understand your order")
    if selection == 3:
        print ("1.steak platter")
        print("2. alfredo platter ")
        print("3. chicken parm platter")
        print("Evening what do you want from are end of the day menu")
       
        food= int(input())
        if food == 1:
            print("good choice steak platter")
        elif food == 2:
            print("good choice alfredo platter")
        elif food== 3:
            print("chicken parm good idea")
        else:
            print("sorry dont understand your order")
        PlatterPalace()    
PlatterPalace()





































