from flask import Flask, render_template, request
from dotenv import load_dotenv
from datetime import datetime
import requests
import os

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("API_KEY")

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None

    if request.method == "POST":
        city = request.form["city"]

        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={API_KEY}&units=metric"
        )

        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            weather = {
                        "city": data["name"],
                        "country": data["sys"]["country"],
                        "temp": round(data["main"]["temp"]),
                        "feels_like": round(data["main"]["feels_like"]),
                        "humidity": data["main"]["humidity"],
                        "wind": data["wind"]["speed"],
                        "pressure": data["main"]["pressure"],
                        "visibility": data["visibility"] // 1000,
                        "description": data["weather"][0]["description"].title(),
                        "icon": data["weather"][0]["icon"],
                        "main": data["weather"][0]["main"],
                        "sunrise": datetime.fromtimestamp(
                            data["sys"]["sunrise"]
                        ).strftime("%I:%M %p"),
                        "sunset": datetime.fromtimestamp(
                            data["sys"]["sunset"]
                        ).strftime("%I:%M %p")
                    }
        else:
            error = "City not found!"

    return render_template(
        "index.html",
        weather=weather,
        error=error
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)