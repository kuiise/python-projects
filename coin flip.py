import random

def tryagain():
    tagain = str(input("Try again? (Y/N): ")).upper().strip()
    if tagain == "Y":
        runcoinflip()
    elif tagain == "N":
        exit()
    else:
        print("That wasn't a valid input.")
        tryagain()

def runcoinflip():

    ask = str(input("Would you like to flip the coin? (Y/N): ")).upper().strip()

    if ask == "Y":
        coinflip = random.random()
        if coinflip <= 0.5:
            print("Your coin came up tails!")
        else:
            print("Your coin came up heads!")
    elif ask == "N": 
        exit()
    else:
        print("That wasn't a valid input")
        runcoinflip()

runcoinflip()
