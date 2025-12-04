# shopping list

shopping = []

def makeanychanges():
    makechanges = str(input("Would you like to make any changes to your list? (Yes/No): ")).strip().lower()

    if makechanges == "yes"
        addorremove = str(input("Would you like to add or remove items from your list? (Add/Remove): ")).strip().lower()
        if addorremove == "add":
            main()
        elif addorremove == "remove":
            removefromlist()
        else:
        print("That wasn't a valid option, please try again")
        makeanychanges()

    elif makechanges == "no":
            print()
            print("Your final shopping list is:")
            print(shopping)
            exit()
    else:
        print("That wasn't a valid option, please try again")
        makeanychanges()



def seeinside():
    viewbasket = str(input("Would you like to see what's on your list? (Yes/No): ")).strip().lower()

    if viewbasket == "yes":
        print()
        print("Your current shopping list:")
        for stuff in shopping:
            print(stuff)
        print()
    elif viewbasket == "no":
        addtolist()
    else:
        print("That wasn't a valid option, please try again")
        seeinside()

def removefromlist():
    removeitems = str(input("Would you like to remove anything from your list? (Yes/No): ")).strip().lower()

    if removeitems == "yes":
        whattoremove = str(input("What would you like to remove from the list?: ")).strip().lower()
        whattoremove = whattoremove.capitalize()
        shopping.remove(whattoremove)
        addtolist()
        removefromlist()
    elif removeitems == "no":
        print("Your final list is:")
        print(shopping)
        exit()
    else:
        print("That wasn't a valid option, please try again")
        removefromlist()

def main():
    item = str(input("Please enter the item you would like to add to your shopping list: ")).strip().lower()
    item = item.capitalize()
    shopping.append(item)
    seeinside()
    addtolist()
    removefromlist()


main()







