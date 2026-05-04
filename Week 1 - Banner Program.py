#Party calculator
#Programmer: your name
#Date: todays' date
# variables we will be using: 
#         bannerWidth, bannerLength, costPerSqInch, bannerArea, totalCost
#provide welcome statement and simple directions; enter values when prompted
print("Party calculator")

#get the input
bannerWidth = float(input("Please enter the banner width: "))
bannerLength = float(input("Please enter the banner length: "))
costPerSqIn = float(input("Please enter the cost per square inch: "))

#Calculate the banner area and total cost
bannerArea = bannerWidth * bannerLength
totalCost = bannerArea * costPerSqIn

#Display the total cost
print("The total cost of the banner is ",totalCost)
print("Thank you for using the party calculator")
