
import requests
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


def search_web(question):

    if "weather" in question.lower():

        city = question.split(" in ")[-1].replace("?", "").strip()

        response = requests.get(
            "https://wttr.in/" + city + "?format=j1"
        )

        data = response.json()
        weather = data["current_condition"][0]

        answer = f"""
                Current Weather Report for {city}

                The current temperature in {city} is {weather['temp_C']}°C.
                It feels like {weather['FeelsLikeC']}°C.

                Weather Condition: {weather['weatherDesc'][0]['value']}

                Humidity: {weather['humidity']}%
                Wind Speed: {weather['windspeedKmph']} km/h
                Wind Direction: {weather['winddir16Point']}
                Cloud Cover: {weather['cloudcover']}%
                Visibility: {weather['visibility']} km
                UV Index: {weather['uvIndex']}

                This is the latest weather information retrieved
                from the weather service.
                """

        return {
            "answer": answer
        }
