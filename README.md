# 🌤 Flask Weather Forecast App

A modern weather forecasting web application built with **Python Flask** that provides real-time weather information for any city using the **OpenWeather API**.

---

## 📸 Preview

![Weather App Homepage](screenshots/homepage.png)

---

## ✨ Features

- 🔍 Search weather by city
- 🌡 Current temperature
- 🌤 Weather condition
- 🌡 Feels Like temperature
- 💧 Humidity
- 💨 Wind Speed
- 👀 Visibility
- 🌅 Sunrise
- 🌇 Sunset
- 🌍 Country information
- 🎨 Dynamic background based on weather
- 📱 Responsive design
- ⚡ Fast and lightweight Flask application

---

## 🛠 Technologies Used

- Python 3
- Flask
- HTML5
- CSS3
- JavaScript
- OpenWeather API
- Gunicorn
- Nginx
- AWS EC2

---

## 📂 Project Structure

```
weather-app/
│
├── app.py
├── requirements.txt
├── .env
├── README.md
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    └── index.html
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/weather-app.git
```

```bash
cd weather-app
```

---

### Create Virtual Environment

Windows

```bash
python -m venv venv
```

Linux

```bash
python3 -m venv venv
```

---

### Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux

```bash
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure Environment Variables

Create a `.env` file in the project root.

```
API_KEY=YOUR_OPENWEATHER_API_KEY
```

Get your API key from:

https://openweathermap.org/api

---

## ▶️ Run the Application

```bash
python app.py
```

Visit

```
http://127.0.0.1:5000
```

---

## 🌐 Deployment

This application is production-ready and can be deployed using:

- AWS EC2
- Gunicorn
- Nginx
- systemd

Run with Gunicorn:

```bash
gunicorn --bind 0.0.0.0:8000 app:app
```

---

## 📦 Requirements

```
Flask
requests
python-dotenv
gunicorn
```

Install using

```bash
pip install -r requirements.txt
```

---

## 📷 API Used

OpenWeather API

Documentation

https://openweathermap.org/api

---

## 💡 Future Improvements

- 5-Day Forecast
- Weather Search History
- Favorite Cities
- Animated Weather Icons
- Dark Mode
- Location Detection
- Docker Support
- GitHub Actions CI/CD
- HTTPS using Let's Encrypt

---

## 👨‍💻 Author

**Bhabajyoti Kalita**

GitHub:
https://github.com/BhabajyotiKalita

LinkedIn:
https://linkedin.com/in/bhabajyotikalita

---
