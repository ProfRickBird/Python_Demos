#Purpose: Create Celsius plot comparing period 1 and period 2
#Name: Your name
#Date: Your date
import pandas as pd
import matplotlib.pyplot as plt
df1 = pd.read_csv("formatdata.csv") #baseline data is period 1 (older)
#df2 = pd.read_csv("formatdata2.csv") #data for period 2 (more recent)
plt.figure()
df1.Fahrenheit.plot(label = 'Fahrenheit ')
df1.Humidity.plot(label = 'Humidity')
plt.legend(loc='best')
plt.suptitle('Temperature vs Humidity')
plt.show()
