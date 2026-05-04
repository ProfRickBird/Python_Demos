# Catch the Runtime error
# Enter  'two'  for the input. What happens now?
num_emps = -1
while num_emps == -1:
    try:
        num_emps = int( input("Enter number of employees: ") )
        print( "Number of Employees: {:d}".format(num_emps) )
    except ValueError:
        print("Error. Please use numbers only.")
        
print( "Goodbye!" )
