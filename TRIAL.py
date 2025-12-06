import random
import requests
import tkinter as tk
from tkinter import messagebox

API_KEY = "4368d49221ac434521fc50cdda4727ea"
BASE_URL = "http://api.weatherstack.com/current"

def get_weather():
    city = city_entry.get().strip()
    if not city:
        messagebox.showwarning("Input Error", "Enter a city name.")
        return

    try:
        url = f"{BASE_URL}?access_key={API_KEY}&query={city}"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        if "current" not in data:
            raise ValueError("Invalid API response")

        current = data["current"]
        city_name = data["location"]["name"]

        temp = current["temperature"]
        humidity = current["humidity"]
        desc = current["weather_descriptions"][0]

        desc_label.config(text=f"{city_name}: {desc}")
        temp_value.config(text=f"{temp}°C")
        humidity_value.config(text=f"{humidity}%")

        update_forecast(temp, humidity)

    except Exception:
        messagebox.showerror("Error", "City not found or API issue.")


def update_forecast(base_temp, base_humid):
    for widget in forecast_frame.winfo_children():
        widget.destroy()

    descriptions = ["Sunny", "Cloudy", "Rainy", "Stormy", "Clear", "Foggy"]

    for i in range(6):
        temp = base_temp + random.randint(-2, 2)
        humid = min(max(base_humid + random.randint(-5, 5), 0), 100)
        desc = random.choice(descriptions)

        card = tk.Frame(forecast_frame, bg="#1a1a1a", bd=1, relief="ridge")
        card.grid(row=0, column=i, padx=5)

        tk.Label(card, text=f"{i+1} PM",
                 bg="#1a1a1a", fg="white").pack()

        tk.Label(card, text=f"{temp}°C",
                 bg="#1a1a1a", fg="#00ffaa", font=("Helvetica", 12, "bold")).pack()

        tk.Label(card, text=desc,
                 bg="#1a1a1a", fg="white").pack()


# ---------------------- UI ----------------------

root = tk.Tk()
root.title("Weather Forecast App")
root.geometry("700x900")
root.configure(bg="#0c0c0c")

# Title
tk.Label(root, text="🌤 Weather Forecast", fg="#00ffaa", bg="#0c0c0c",
         font=("Helvetica", 28, "bold")).pack(pady=20)

# City Input
city_entry = tk.Entry(root, font=("Helvetica", 18),
                      bg="#1a1a1a", fg="#00ffaa",
                      insertbackground="#00ffaa", width=18)
city_entry.pack(pady=10)

tk.Button(root, text="Search", command=get_weather,
          font=("Helvetica", 14, "bold"),
          bg="#00ffaa", fg="black", width=12).pack(pady=10)

# Description
desc_label = tk.Label(root, text="", bg="#0c0c0c",
                      fg="white", font=("Helvetica", 20, "bold"))
desc_label.pack(pady=10)

# Temperature + Humidity Cards
info_frame = tk.Frame(root, bg="#0c0c0c")
info_frame.pack(pady=20)

temp_frame = tk.Frame(info_frame, bg="#1a1a1a", padx=20, pady=20)
temp_frame.grid(row=0, column=0, padx=10)

humidity_frame = tk.Frame(info_frame, bg="#1a1a1a", padx=20, pady=20)
humidity_frame.grid(row=0, column=1, padx=10)

temp_value = tk.Label(temp_frame, text="--°C", fg="#00ffaa",
                      bg="#1a1a1a", font=("Helvetica", 22, "bold"))
temp_value.pack()

humidity_value = tk.Label(humidity_frame, text="--%", fg="#00ffaa",
                          bg="#1a1a1a", font=("Helvetica", 22, "bold"))
humidity_value.pack()

# Forecast Section
tk.Label(root, text="Next 6 Hours", fg="#00ffaa",
         bg="#0c0c0c", font=("Helvetica", 20, "bold")).pack(pady=10)

forecast_frame = tk.Frame(root, bg="#0c0c0c")
forecast_frame.pack(pady=10)

root.mainloop()
