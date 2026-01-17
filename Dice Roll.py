
# DICE GAME #
import random 
while True :
    chois=input("wanna play (Y/N) : ").capitalize().strip()
    if chois == "Y":
        try:
            num=int(input("how many time u wanna play : ").strip())    
            while num >= 0 :
                if num == 0 :
                    print('YOUR TRYS IS FINISHED')
                    break 
                else :    
                    try :
                        answer=input("Roll the dice (Y/N) : ").capitalize().strip()       
                        if answer== "Y" :
                            random_no = random.randint(1,6)
                            random_no_two= random.randint(1,6)
                            print(f"({random_no},{random_no_two})")
                            num -= 1
                            print(f"{num} trys are left ")
                        elif answer == "N":
                            print("ok...")
                            break
                        else :
                            raise ValueError
                    except ValueError :
                        print("ValueError") 
                            
        except ValueError:
            print("write No. please")
    elif chois == "N":
        print("Goodbye")
        break
    else :
        print("Please enter Y or N")                          

