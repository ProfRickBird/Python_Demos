# Enter letters for the inputs. What happens?
# Enter zero for gallons_used. What happens?

miles_driven = float( input("Enter miles driven: ") )
gallons_used = float( input("Enter gallons used: ") )

mpg = miles_driven / gallons_used

print( "Miles Per Gallon: {:,.1f}".format(mpg) )
