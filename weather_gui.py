import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
import io

API_KEY = "xxxxxxxxxxxxxxxx"  # Replace with your actual OpenWeatherMap key
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather():
    city = city_entry.get().strip()
    state = state_entry.get().strip()
    country = "US"  
    
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name.")
        return

    # Format query: city,state,country
    query = f"{city},{state},{country}" if state else f"{city},{country}"
    request_url = f"{BASE_URL}?q={query}&appid={API_KEY}&units={unit_var.get()}"

    try:
        response = requests.get(request_url)
        if response.status_code == 200:
            data = response.json()
            weather_desc = data['weather'][0]['description'].title()
            temp = round(data['main']['temp'])
            feels_like = round(data['main']['feels_like'])
            humidity = data['main']['humidity']
            wind = data['wind']['speed']
            
            icon_code = data['weather'][0]['icon']
            icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
            icon_img = Image.open(io.BytesIO(requests.get(icon_url).content))
            icon_photo = ImageTk.PhotoImage(icon_img)
            icon_label.config(image=icon_photo)
            icon_label.image = icon_photo
            
            result_label.config(
                text=f"{city.title()}, {state.upper() if state else ''}\n"
                     f"{weather_desc}\n"
                     f"Temperature: {temp}°{ 'F' if unit_var.get() == 'imperial' else 'C'} "
                     f"(Feels like {feels_like}°)\n"
                     f"Humidity: {humidity}%  |  Wind: {wind} mph"
            )
        else:
            messagebox.showerror("Error", "City not found. Try again.")
    except requests.exceptions.RequestException:
        messagebox.showerror("Error", "Network error. Check your internet.")
def detect_location():
    try:
        ip_info = requests.get("http://ip-api.com/json").json()
        city_entry.delete(0, tk.END)
        city_entry.insert(0, ip_info['city'])
        state_entry.delete(0, tk.END)
        state_entry.insert(0, ip_info['region'])
    except:
        messagebox.showwarning("Warning", "Could not detect location.")


# GUI setup
root = tk.Tk()
root.title("Weather App")
root.geometry("600x500")
root.config(bg="#1e1e1e") 
root.columnconfigure(0, weight=1)  
root.rowconfigure(0, weight=1)     


# Title
title_label = tk.Label(root, text="Weather App", font=("Arial", 18, "bold"), fg="white", bg="#1e1e1e")
title_label.pack(pady=10)

# City input
city_label = tk.Label(root, text="City:", font=("Arial", 12), fg="white", bg="#1e1e1e")
city_label.pack()
city_entry = tk.Entry(root, font=("Arial", 14))
city_entry.pack(pady=5)

# State input
state_label = tk.Label(root, text="State (optional):", font=("Arial", 12), fg="white", bg="#1e1e1e")
state_label.pack()
state_entry = tk.Entry(root, font=("Arial", 14))
state_entry.pack(pady=5)

# Unit toggle
unit_var = tk.StringVar(value="imperial") 
unit_frame = tk.Frame(root, bg="#1e1e1e")
unit_frame.pack(pady=5)
tk.Radiobutton(unit_frame, text="°F", variable=unit_var, value="imperial", fg="white", bg="#1e1e1e", selectcolor="#1e1e1e").pack(side="left")
tk.Radiobutton(unit_frame, text="°C", variable=unit_var, value="metric", fg="white", bg="#1e1e1e", selectcolor="#1e1e1e").pack(side="left")

# Auto-detect location here
detect_location()

# Button
get_button = tk.Button(root, text="Get Weather", font=("Arial", 12), command=get_weather, bg="#0078D7", fg="white")
get_button.pack(pady=5)

# Icon
icon_label = tk.Label(root, bg="#1e1e1e")
icon_label.pack(pady=5)

# Result text
result_label = tk.Label(root, text="", font=("Arial", 12), fg="white", bg="#1e1e1e", justify="center")
result_label.pack(pady=10)

root.mainloop()
