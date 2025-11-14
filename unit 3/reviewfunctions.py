def signup():
    dob = input ('what year were you born? ')
    tiktok_kids =[]
    tiktok_teens = []
    tiktok_standard =[]
    #8 - 12 kids
    # 13 - 18 is teen
    # 19 > is an adult
    currntyr = 2025
    usrAge = currntyr- dob
    if usrAge > 8 and usrAge < 12:
        print("welcome to tiktok kids")
        tiktok_kids.append(usrAge)
    elif usrAge > 13 and usrAge < 18:
        print("welcome to tiktok teens")
        tiktok_teens.append(usrAge)
    elif usrAge > 19:
        print("welcome to tiktok standard")
        tiktok_standard.append(usrAge)
   