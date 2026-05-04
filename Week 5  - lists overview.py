my_list = []

my_numbers = [2.1, 4.2, 6.3, 8.4]

print( my_numbers )

print( my_numbers[2] )

my_numbers.append(13.4)

print( my_numbers )

for i in range(0, 5):
    print( i )
    print( my_numbers[i] )
    
for i in range(5):
    my_numbers.append( float(input("Enter a number: ")))
    
print( my_numbers )

last = my_numbers.pop();
print("last:", last)

my_numbers.remove(6.3)
print( my_numbers )

location = my_numbers.index(13.4)
print("location:", location)

print("length:",len(my_numbers) )

for i in range(len(my_numbers)):
    print(my_numbers[i])

for num in my_numbers:
    print( "number:", num )


