# Catch the Runtime error
# Enter  'two'  for the input. What happens now?
try:
    num_emps = int( input("Enter number of employees: ") )
    print( "Number of Employees: {}".format(num_emps) )
except ValueError:
	print("Error. Please use numbers only.")
    
print("Goodbye!")
