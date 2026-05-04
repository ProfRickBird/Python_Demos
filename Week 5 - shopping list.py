# methods at the top
def add_item(shopping_list):
    item = input("\nEnter item to add: ")
    shopping_list.append(item)
    
def remove_item(shopping_list):
    item = input("\nEnter item to remove: ")
    shopping_list.remove(item)
    
def show_items(shopping_list):
    print("\nShopping List:\n")
    for item in shopping_list:
        print("* " + item)

# application code below the methods

# Shopping List
# create a list and the application
shopping_list = []
choice = 0

# start the loop that runs until 4 is entered
while choice != 4:
    # show menu
    print("\n\nShopping List Menu\n")
    print("1) Add item")
    print("2) Remove item")
    print("3) Show list")
    print("4) Exit")
    
    # get user's choice
    choice = int( input("\nEnter your choice: ") )
    
    # run code based on the user's choice
    if choice == 1:
        add_item(shopping_list)
    elif choice == 2:
        remove_item(shopping_list)
    elif choice == 3:
        show_items(shopping_list)
    elif choice == 4:
        print("\nGoodbye!")
    else:
        print("\nError. Please select from menu.")

