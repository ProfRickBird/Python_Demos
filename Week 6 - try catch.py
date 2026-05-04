

# get age and show message
age = -1
while age == -1:
    try:
        age = int( input('Enter your age: ') )
    except ValueError:
        print('\nError. Please use numbers only.\n')
    
if age >= 65:
    print('\nEnjoy your retirement!')
elif age >= 25:
    print("\nYour insurance rates are coming down!")
elif age >= 21:
    print('\nYou can legally drink!')
elif age >= 18:
    print("\nYou can vote!")
elif age >= 16:
    print("\nYou can drive if you pass the test!")
else:
    print("\nEnjoy your youth!")

