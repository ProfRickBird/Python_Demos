#Name: Rick Bird
#Date: 4/14/2025
#Purpose: Gather weather data and create a plot

from noaa_sdk import noaa
import matplotlib.pyplot as plt
import datetime

'''
def c_to_f(celsius):
    fahr = celsius * 9 / 5 + 32
    return fahr
'''

# set application variables
name="Rick Bird"
today = datetime.datetime.now()
past = today - datetime.timedelta(days=10)
startDate = past.strftime("%Y-%m-%d") #startDate='2024-01-14'
endDate = today.strftime("%Y-%m-%d") #endDate='2024-01-22'

# get NOAA data from api
n = noaa.NOAA()
observations = n.get_observations('85021','US',start=startDate,end=endDate)

# create two lists to store temperature and humidity 
temp = []
humidity =[]

for obs in observations:
    # add data to lists and show the data
    temp.append(obs['temperature']['value'])
    humidity.append(obs['relativeHumidity']['value'])
    print(obs['timestamp'] ,"\t",
          obs['temperature']['value'], "\t",
          obs['relativeHumidity']['value'], "\t",
          obs['textDescription'])  

# clean your data!
temp = list(filter(None, temp))
humidity = list(filter(None, humidity))

# print temperature vs humidity plot
plt.figure()
plt.plot(temp, label = "Temperature")
plt.plot(humidity, label="Humidity")
plt.legend()
plt.suptitle('Temperature Vs Humidity for ' + name)
plt.savefig('weather.png')

# create a box plot of the data
plt.figure()
box_data = [temp, humidity]
plt.boxplot(box_data, labels=['Temperature','Humidity'])
plt.suptitle("Box Plot")
plt.savefig('boxplot.png')

# print statistics of weather data
avg_temp = sum(temp)/len(temp)
low_temp = min(temp)
high_temp = max(temp)
print('\nWeather Statistics')
print(f'The average temperature was: {avg_temp:.2f}')
print(f'The lowest temperature was: {low_temp}')
print(f'The highest temperature was: {high_temp}')

'''
print()
avg_f = c_to_f(avg_temp)
low_f = c_to_f(low_temp)
high_f = c_to_f(high_temp)
print(f'The average fahrenheit temperature was: {avg_f:.2f}')
print(f'The lowest fahrenheit temperature was: {low_f}')
print(f'The highest fahrenheittemperature was: {high_f}')
'''