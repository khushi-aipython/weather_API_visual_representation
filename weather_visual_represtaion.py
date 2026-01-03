#-------importing main modules to run the project------
import requests
import matplotlib.pyplot as plt
import seaborn as sns

#------- fetch ,responses and formatting-----------
def fetch_weather_data(city, api_key):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    return response.json()


#----------extracts weather---------
def extract_weather_data(data):
    return {
        "Temperature (°C)": data["main"]["temp"],
        "Humidity (%)": data["main"]["humidity"],
        "Pressure (hPa)": data["main"]["pressure"]
    }

#---------visulaizations------------
def visualize_weather(weather_data, city):
    sns.set(style="whitegrid")
    plt.figure(figsize=(6, 4))
    plt.bar(weather_data.keys(), weather_data.values(), color="skyblue")
    plt.title(f"Weather Data for {city}")
    plt.ylabel("Values")
    plt.show()


#-----------call to action----------
def main():
    API_KEY = input("Enter your API here:")
    CITY = input("Enter your city here:")
    data = fetch_weather_data(CITY, API_KEY)
    weather_data = extract_weather_data(data)
    visualize_weather(weather_data, CITY)

if __name__ == "__main__":
    main()
