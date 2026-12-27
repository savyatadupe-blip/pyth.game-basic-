print("Welcome to my first game!")
name= input("What is your name? ")
print("Okay",name ,"lets get started! ")

age= int(input("Enter your age: "))
print("Hi" , name, "so you are",age)
if age>=18:
    print("You're eligible to play! ");
    wants_to_play=input("Do you want to play? ").upper()
    if wants_to_play=="YES":
        print("lets get started ! ")
        left_right=input("do you want to go left or right(left/right)? ").lower()


        if left_right=="left":
            print("You reach a haunted house!" )
            in_walkaway=input("Do you want go in or walk away(in/walkaway)? ").lower()

            if in_walkaway=="in":
                print("You get killed by a ghost and loose!")
            else:
                print("You get eaten by a bear and loose!")

        elif left_right=="right":
            print("you reach a lake" )
            around_swim=input("Do you want to go around or swim (around/swim)").lower()

            if around_swim=="around":
                print("You met jesus on the way! and loose ")
            else:
                print("you are safe and you reach next side! ")
                home_stay=input("Do you wanna go home or stay(go/stay)? ").lower()
                if home_stay=="go":
                    print("you get scolded for comming home late and die! ")
                else:
                    print("you win the game and get to meet Mr.Beast!! YAYYYYY ")
        else:
            print("You loose")

    else:
        print("Cya:)")    


else:
    print("You're not eligible to play kid....")

    
