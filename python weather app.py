import tkinter as tk
from tkinter import messagebox
import requests
from datetime import datetime

def get_weather():
    city = city_entry.get()
    api_key = "15afc58d7dbe3381360268c511672d3f"  # Replace with your OpenWeatherMap API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        response = requests.get(url)
        data = response.json()
        if data["cod"] == 200:
            main = data["main"]
            wind = data["wind"]
            sys = data["sys"]
            weather = data["weather"][0]
            temperature = main["temp"]
            humidity = main["humidity"]
            pressure = main["pressure"]
            wind_speed = wind["speed"]
            description = weather["description"].capitalize()
            sunrise = datetime.fromtimestamp(sys["sunrise"]).strftime('%H:%M:%S')
            sunset = datetime.fromtimestamp(sys["sunset"]).strftime('%H:%M:%S')
            
            weather_text = (
                f"Weather Report for {city.title()} ({sys['country']}):\n"
                f"Temperature      : {temperature}°C\n"
                f"Humidity         : {humidity}%\n"
                f"Pressure         : {pressure} hPa\n"
                f"Wind Speed       : {wind_speed} m/s\n"
                f"Weather          : {description}\n"
                f"Sunrise          : {sunrise}\n"
                f"Sunset           : {sunset}\n"
            )
            weather_output.config(text=weather_text)
        else:
            messagebox.showerror("Error", "City Not Found or API Error.")
            weather_output.config(text="")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to get data:\n{e}")
        weather_output.config(text="")

# Set up the GUI
root = tk.Tk()
root.title("Weather App")
root.geometry("400x350")

# City input
tk.Label(root, text="Enter City:", font=("Arial", 12)).pack(pady=10)
city_entry = tk.Entry(root, width=30, font=("Arial", 12))
city_entry.pack()

# Button to fetch weather
tk.Button(root, text="Get Weather", font=("Arial", 12), command=get_weather).pack(pady=10)

# Area to display weather info
weather_output = tk.Label(root, text="", font=("Arial", 12), justify="left")
weather_output.pack(pady=10)

root.mainloop()
