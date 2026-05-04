# Logic error ===========================

# methods at the top
def calculate_total( amount, tax_rate ):
    total_cost = amount + (amount * tax_rate / 100)
    return total_cost

# run code below the methods
sale_amount = float( input("Enter sale amount: ") )
tax_rate = float( input("Enter tax rate: ") )
total = calculate_total( sale_amount, tax_rate )
print( "Total Cost with Tax: ${:,.2f}".format(total) )
