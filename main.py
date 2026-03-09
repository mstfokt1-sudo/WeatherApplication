import tkinter as tk
import requests


def get_weather():
    city = city_entry.get()
    # Önce şehrin koordinatlarını (lat, lon) bulmamız lazım (Geocoding)
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"

    try:
        geo_res = requests.get(geo_url).json()
        if "results" in geo_res:
            lat = geo_res["results"][0]["latitude"]
            lon = geo_res["results"][0]["longitude"]

            # Koordinatlarla hava durumunu çekiyoruz
            weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
            w_res = requests.get(weather_url).json()

            temp = w_res["current_weather"]["temperature"]
            info_label.config(text=f"{city.upper()}\n{temp}°C")
            window.configure(bg="#87CEEB")  # Açık mavi arkaplan
        else:
            info_label.config(text="City not found!")
    except:
        info_label.config(text="Connection Error!")


# --- UI (Arayüz) ---
window = tk.Tk()
window.title("Free Weather App")
window.geometry("300x400")

city_entry = tk.Entry(window, font=("Arial", 14))
city_entry.pack(pady=20)

tk.Button(window, text="Search", command=get_weather).pack()

info_label = tk.Label(window, text="", font=("Arial", 16))
info_label.pack(pady=50)

window.mainloop()