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
    num1 = int(input("Please enter an even number between 10 and 50 (inclusive): "))
    if num1 > 50 or num1 < 10 or num1 % 2 != 0:
        print("That wasn't a valid input")
        tryagain()

    elif num1 <= 50 and num1 >= 10:
        gen = random.randint(10, 100)
        if gen % 7 == 0:
            if num1 >= gen:
                output = num1 + gen
                print(f"The generated numbe, {gen}, is smaller than or equal to your number, so both numbers will be added together.")
                print(f"Your number, {num1}, added to the generated number, {gen}, gives the answer {output}.")
            else:
                print(f"The generated number, {gen}, is greater than your number, so both numbers will be multiplied together")
                output = num1 * gen
                print(f"Your number, {num1}, multiplied by the generated number, {gen}, gives the answer {output}.")
        else:
            print(f"The generated number, {gen}, is not divisible by 7, so both numbers will be multiplied together")
            output = num1 * gen
            print(f"Your number, {num1}, multiplied by the generated number, {gen}, gives the answer {output}.")
            
    else:
        print("That wasn't a valid input")
        tryagain()

main()