import random

#defining the "play again" function to use later
def playagain():
    pagain = str(input("Play again? (Y/N): ")).upper().strip()
    if pagain == "Y":
        main()
    elif pagain == "N":
        exit() #
    else:
        print("That wasn't a valid input. Try again.")
        playagain()

#defining main part of the program
def main():
    choice = str(input("Please choose a difficulty (easy, medium, hard): ")).lower().strip()



    if choice == "easy":
        easydif = int(input("You chose the easy difficulty, please guess a number from 1-10: "))
        gvalue = random.randint(1, 10) #making the variable "gvalue" be a random number from 1-10
        if easydif == gvalue:
           print(f"You guessed right! My number was also {gvalue}!")
        else:
            print(f"Sorry, that wasn't the right guess. My guess was {gvalue}.")
        playagain() #defined above

    

    elif choice == "medium":
        meddif = int(input("You chose the medium difficulty, please guess a number from 1-50: "))
        gvalue = random.randint(1, 50) #making the variable "gvalue" be a random number from 1-50
        if meddif == gvalue:
            print(f"You guessed right! My number was also {gvalue}!")
        else:
            print(f"Sorry, that wasn't the right guess. My guess was {gvalue}.")  
        playagain() #defined above



    elif choice == "hard":
        harddif = int(input("You chose the hard difficulty, please guess a number from 1-100: "))
        gvalue = random.randint(1, 100) #making the variable "gvalue" be a random number from 1-100
        if harddif == gvalue:
            print(f"You guessed right! My number was also {gvalue}!")
        else:
            print(f"Sorry, that wasn't the right guess. My guess was {gvalue}.")
        playagain() #defined above



    else:
        print("That wasn't a valid option")
        main()

#calling main to actually start the program
main()



