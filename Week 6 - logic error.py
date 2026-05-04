# restaurant bill calculator
def calculate_taxes(subtotal, tax_rate):
    if tax_rate > 1.0:
        tax_rate = tax_rate / 100
    taxes = subtotal * tax_rate
    return taxes
    
def calculate_tip(subtotal, tip_percent):
    if tip_percent > 1.0:
        tip_percent /= 100
    tip = subtotal * tip_percent
    return tip

# ----------------------------------------
# methods go at the top or a separate file
# ----------------------------------------
total = float( input('Enter subtotal: ') )
city_tax_rate = float( input('Enter tax rate: ') )
service_percent = float( input('Enter tip percent: ') )

taxes = calculate_taxes(total, city_tax_rate)
tip = calculate_tip(total, service_percent)
grand_total = total + taxes + tip

# print the receipt
print('\n\nMeal Receipt\n')
print(f'Subtotal: {total:10,.2f}')
print(f'Taxes: {taxes:13,.2f}')
print(f'Tip: {tip:15,.2f}')
print(f'Grand Total: {grand_total:7,.2f}')