# create empty list
deposits = []

# get bank deposits
single = 0.0

while single >= 0:
    single = float( input("Enter deposit amount (-1 to end): ") )
    if single >= 0:
        deposits.append(single)
        
# show the deposits
print()
print( deposits )


total = 0.0
count = 0

for i in range(0, len(deposits)):
    total += deposits[i]     # total = total + deposits[i]
    count += 1
    
print('\nTotal Deposits: ${:.2f}'.format(total))
print('Number of Deposits: {}'.format(count))

average = total / len(deposits)  # count

print("Average Deposit: ${:.2f}".format(average))

# calculate smallest and largest
smallest = 999999999.0
largest = -1

for single in deposits:
    if single < smallest:
        smallest = single
        
    if single > largest:
        largest = single
        
print("\nSmallest: ${:.2f}".format(smallest))
print("Largest: ${:.2f}".format(largest))
