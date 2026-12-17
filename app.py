import requests
import streamlit as st
from dotenv import load_dotenv
import os

st.set_page_config(page_title="Weather App", page_icon="⛅", layout="wide")

st.title("⛅ Weather App")

st.write('Enter a city name to get the current weather information.')

city = st.text_input('Enter city name:').strip()

load_dotenv()
API_KEY = os.getenv("WEATHER_API_KEY")

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if(st.button('Get Weather')):
    response = requests.get(API_URL)
 #response.json() method is used to convert the response from the API into a JSON object which can be easily parsed and used in the application.
    if response.status_code == 200:
        data = response.json()
        st.success ("Weather data fetched successfully!")
        
        # fetch the weather detail in variables
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main']
        name = data['name']
        country = data['sys']['country']
    
        st.subheader(f"Weather Information for {name}, {country}")
    
    
        col1, col2 = st.columns(2)
        col3, col4 = st.columns(2)
        col1.metric('Temperature', f"🌡️{temperature} °C")
        col2.metric('Humidity', f"💧{humidity} %")
        col3.metric('Wind Speed', f"💨{wind_speed} m/s")
        col4.metric('Weather', f"☁️{weather}")
    
    else:
        st.error("Invalid city name. Please enter a valid city name.")