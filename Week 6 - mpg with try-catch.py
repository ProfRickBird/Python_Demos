# Add try-catch error handling based on the error received

try:
    miles_driven = float( input("Enter miles driven: ") )
    gallons_used = float( input("Enter gallons used: ") )

    mpg = miles_driven / gallons_used

    print( "\nMiles Per Gallon: {:,.1f}".format(mpg) )
except ValueError:
    print( "\nError. Please use numbers only." )
except ZeroDivisionError:
    print( "\nError. Gallons used cannot be zero." )
except:
    print( "\nError. Unknown error occurred." )
finally:
    print( "\nfinally block runs every time (clean up)." )
