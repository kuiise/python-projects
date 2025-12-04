import random

def tryagain():
    tagain = str(input("Try again? (Y/N): ")).upper().strip()
    if tagain == "Y":
        main()
    elif tagain == "N":
        exit()
    else:
        print("That wasn't a valid input.")
        tryagain()



def main():
    upgrade = str(input("Would you like to upgrade your gear? There is a 40% chance of the upgrade failing (Y/N): ")).upper().strip()
    if upgrade == "Y":
        success = random.random()
        if success < 0.4:
            print("Your item has failed the upgrade.")
            tryagain()
        else:
            print("Your item has succesfully been upgraded!")
    elif upgrade == "N":
        exit()
    else:
        print("That wasnt a valid input.")
        main()

main()


        

