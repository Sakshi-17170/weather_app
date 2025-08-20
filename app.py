from flask import Flask, render_template, request, jsonify
import requests
from datetime import datetime

app = Flask(__name__)

# ⚠️ Put your OpenWeatherMap API key here
API_KEY = "97f27f40cb235be32bd87769aa2815de"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/weather", methods=["POST"])
def weather():
    data = request.get_json()
    lat = data.get("lat")
    lon = data.get("lon")
    city = data.get("city")
    
    if city:  # Search by city name
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    else:  # Search by GPS
        url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    weather_data = response.json()

    if weather_data.get("cod") != 200:
        return jsonify({"error": weather_data.get("message", "Error fetching weather")}), 400

    return jsonify({
        "location": weather_data["name"],
        "temperature": weather_data["main"]["temp"],
        "feels_like": weather_data["main"]["feels_like"],
        "humidity": weather_data["main"]["humidity"],
        "wind_speed": weather_data["wind"]["speed"],
        "description": weather_data["weather"][0]["description"].capitalize(),
        "icon": weather_data["weather"][0]["icon"],
        "sunrise": datetime.fromtimestamp(weather_data["sys"]["sunrise"]).strftime("%H:%M:%S"),
        "sunset": datetime.fromtimestamp(weather_data["sys"]["sunset"]).strftime("%H:%M:%S")
    })

if __name__ == "__main__":
    app.run(debug=True)
