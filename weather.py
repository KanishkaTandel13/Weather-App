
import tkinter as tk
from tkinter import messagebox
import requests

API_KEY = "your_api_key"

def get_weather():
    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning("Input Error", "Please enter a city!")
        return

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        if response.status_code != 200:
            messagebox.showerror(
                "Error", data.get("message", "City not found")
            )
            return

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]
        condition = data["weather"][0]["description"].title()

        result_label.config(
            text=f"""
📍 {data['name']}, {data['sys']['country']}

🌡 Temperature: {temperature} °C
🤔 Feels Like: {feels_like} °C
☁ Condition: {condition}
💧 Humidity: {humidity}%
💨 Wind Speed: {wind} m/s
"""
        )

    except requests.exceptions.RequestException:
        messagebox.showerror(
            "Connection Error", "Please check your internet connection."
        )

# Main window
root = tk.Tk()
root.title("Weather App")
root.geometry("400x450")
root.configure(bg="#DCEEFF")
root.resizable(False, False)

title = tk.Label(
    root, text="🌤 Weather App",
    font=("Arial", 24, "bold"),
    bg="#DCEEFF", fg="#174A7E"
)
title.pack(pady=25)

city_entry = tk.Entry(
    root, font=("Arial", 14),
    justify="center", width=22
)
city_entry.pack(pady=10)
city_entry.insert(0, "Enter city name")

search_btn = tk.Button(
    root, text="Get Weather",
    font=("Arial", 12, "bold"),
    bg="#2878B5", fg="white",
    command=get_weather
)
search_btn.pack(pady=15)

result_label = tk.Label(
    root, text="Enter a city to see its weather!",
    font=("Arial", 12),
    bg="#DCEEFF", fg="#174A7E",
    justify="left"
)
result_label.pack(pady=20)

root.mainloop()
