from Inventorymenu import menu
from inventoryoperation import add,delete,update,display,displayall,exit
from inventoryerror import ItemError,ItemNotfoundError,UpdateError,MissingItemError,AllMissingError

while(True):
    try:
        menu()
        print("-"*50)
        ch=int(input("Enter a choice:"))
        match(ch):

            case 1:
                try:
                    add()
                except ItemError:
                    print("please enter a valid item")
                except ValueError:
                    print("don't enter any wrong argument")

            case 2:
                try:
                    delete()
                except ItemNotfoundError:
                    print("Item is deleted onto inventory application ")
                except  ValueError:
                    print("don't enter any wrong argument")

            case 3:
                try:
                    update()
                except UpdateError:
                    print("update is failed:please try again!")
                except ValueError:
                    print("don't enter any wrong argument")
            case 4:
                try:
                    display()
                except MissingItemError:
                    print("item is missing: please update the item")
                except ValueError:
                    print("don't enter any wrong argument")

            case 5:
                try:
                    displayall()
                except AllMissingError:
                    print("there was a prblm:please check your inventory application")
                except ValueError:
                    print("don't enter any wrong argument")

            case 6:
                exit()

            case _:
                print("your selection is not valid")

    except ValueError:
        print("Don't enter any wrong argument")








