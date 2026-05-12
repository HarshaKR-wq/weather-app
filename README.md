# 🌦️ PyQt5 Weather App

A modern weather application built using Python and PyQt5 that fetches real-time weather data from the OpenWeatherMap API.

---

## ✨ Features

- 🌍 Search weather by city
- 🌡️ Real-time temperature display
- ☁️ Weather condition description
- 😀 Dynamic weather emojis
- ⚠️ Error handling for:
  - Invalid city
  - Invalid API key
  - No internet connection
  - Timeout errors
- 🎨 Modern styled UI using PyQt5 stylesheets
- 🔐 Secure API key storage using `.env`

---

## 🖼️ Preview

- ☀️ Clear Sky
- 🌧️ Rain
- ❄️ Snow
- ⛈️ Thunderstorm
- ☁️ Clouds
- 🌫️ Fog

---

## 🛠️ Technologies Used

- Python
- PyQt5
- Requests
- python-dotenv
- OpenWeatherMap API

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/weather-app.git
cd weather-app
```

---

### 2. Install Dependencies

```bash
pip install PyQt5 requests python-dotenv
```

---

### 3. Create `.env` File

Create a file named:

```bash
.env
```

Inside it:

```env
API_KEY=your_openweathermap_api_key
```

---

### 4. Run the Application

```bash
python main.py
```

---

## 🔑 Get Free API Key

Get your free API key from:

https://openweathermap.org/api

---

## 📁 Project Structure

```bash
weather-app/
│
├── main.py
├── .env
├── .gitignore
└── README.md
```

---

## 🚫 .gitignore

```gitignore
.env
__pycache__/
```

---

## 📷 Weather Emojis

| Weather | Emoji |
|---|---|
| Thunderstorm | ⛈️ |
| Drizzle | 🌦️ |
| Rain | 🌧️ |
| Snow | ❄️ |
| Fog | 🌫️ |
| Clear Sky | ☀️ |
| Clouds | ☁️ |

---

## 📌 API Used

OpenWeatherMap Current Weather API

https://openweathermap.org/current

---

## 👨‍💻 Author

Harsha KR

---

## ⭐ Future Improvements

- 5-day forecast
- Weather icons
- Dark/light mode
- Search history
- Animated UI
- Auto location detection

---
