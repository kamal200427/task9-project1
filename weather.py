import streamlit as st
import requests
import matplotlib.pyplot as plt
from datetime import datetime

API_KEY = "06c921750b9a82d8f5d1294e1586276f"
BASE_URL = "https://api.openweathermap.org/data/2.5/"

def get_weather(city, units="metric"):
    url = f"{BASE_URL}weather?q={city}&appid={API_KEY}&units={units}"
    response = requests.get(url)
    return response.json()

def get_forecast(city, units="metric"):
    url = f"{BASE_URL}forecast?q={city}&appid={API_KEY}&units={units}"
    response = requests.get(url)
    return response.json()


st.set_page_config(page_title="Real-Time Weather App", page_icon="☁️", layout="centered")
st.title("☀️ Real-Time Weather App")


city = st.text_input("Enter City Name", "Kolkata")

unit = st.radio("Select Unit", ("Celsius", "Fahrenheit"))
units = "metric" if unit == "Celsius" else "imperial"

if st.button("Get Weather"):
    weather_data = get_weather(city, units)

    if weather_data.get("cod") != 200:
        st.error(f"Error: {weather_data.get('message', 'Unable to fetch data')}")
    else:
        st.subheader(f"Current Weather in {city}")

        temp = weather_data["main"]["temp"]
        humidity = weather_data["main"]["humidity"]
        sunrise = datetime.fromtimestamp(weather_data["sys"]["sunrise"]).strftime('%H:%M:%S')
        sunset = datetime.fromtimestamp(weather_data["sys"]["sunset"]).strftime('%H:%M:%S')
        description = weather_data["weather"][0]["description"]
        icon = weather_data["weather"][0]["icon"]

        st.image(f"http://openweathermap.org/img/wn/{icon}@2x.png")
        st.write(f"**Temperature:** {temp}° {'C' if units=='metric' else 'F'}")
        st.write(f"**Humidity:** {humidity}%")
        st.write(f"**Condition:** {description.title()}")
        st.write(f"**Sunrise:** {sunrise} 🌅")
        st.write(f"**Sunset:** {sunset} 🌇")

        # Forecast
        forecast_data = get_forecast(city, units)
        st.subheader("5-Day Forecast")

        dates, temps = [], []
        for entry in forecast_data.get("list", []):
            if "12:00:00" in entry["dt_txt"]:  # Midday forecast
                dates.append(entry["dt_txt"].split()[0])
                temps.append(entry["main"]["temp"])

        if dates and temps:
        
            plt.figure(figsize=(8,4))
            plt.plot(dates, temps, marker='o')
            plt.title(f"5-Day Forecast for {city}")
            plt.xlabel("Date")
            plt.ylabel(f"Temp ({'°C' if units=='metric' else '°F'})")
            plt.grid(True)
            st.pyplot(plt)

        st.success("Weather data loaded successfully!")
