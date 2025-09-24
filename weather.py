import os
import requests
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

# Configure Gemini client
genai.configure(api_key=GEMINI_API_KEY)

# Choose model
model = genai.GenerativeModel("gemini-2.5-flash")


def get_weather(city):
    """Fetch weather data from OpenWeatherMap API"""
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        weather_desc = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        return f"The weather in {city} is {weather_desc} with a temperature of {temp}°C (feels like {feels_like}°C)."
    else:
        return f"Sorry, I couldn't fetch weather data for {city}. Please check the city name."


def chat_with_gemini(city):
    """Use Gemini to make the weather info more friendly"""
    weather_info = get_weather(city)

    response = model.generate_content(
        [
            "You are a helpful assistant that explains weather conditions clearly.",
            f"Explain this nicely for a user: {weather_info}"
        ]
    )

    return response.text


# ---- Streamlit UI ----
st.set_page_config(page_title="Weather Chat App (Gemini)")
st.title("🌦️ Weather Chat App (Gemini)")

city = st.text_input("Enter city name:")

if st.button("Get Weather"):
    if city:
        with st.spinner("Fetching weather..."):
            response = chat_with_gemini(city)
        st.subheader("Weather Update 🌍")
        st.write(response)
    else:
        st.warning("Please enter a city name.")
