import requests
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY =os.getenv("WEATHER_API_KEY")

st.set_page_config(
    page_title="Weather App",
    page_icon="🌤️"
)
st.title("Weather App 🌤️")
st.write("Enter a city name to get the current weather information.")
city = st.text_input("Enter City name:")
API_URL=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
if st.button("Get Weather"):
    response=requests.get(API_URL)
    if response.status_code==200:
        st.success("Weather data fetched successfully!")
        data=response.json()
        
        name=data['name']
        country=data['sys']['country']

        temperature=data['main']['temp']
        weather=data['weather'][0]['main']
        humidity=data['main']['humidity']
        wind_speed=data['wind']['speed']
        
        st.subheader(f"Weather in {name}, {country}")  

        col1, col2, col3, col4=st.columns(4)
        col1.metric("Temperature ", f"🌡️{temperature}°C")
        col2.metric("weather", f"🌈{weather}")
        col3.metric("humidity ", f"💧{humidity}%")
        col4.metric("wind speed", f"💨{wind_speed}m/s")

    else:
        st.error("City not found. Please check the city name and try again.")    
        