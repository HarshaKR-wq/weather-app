import sys
import requests
from PyQt5.QtWidgets import (QApplication,QWidget,QLabel,QPushButton,QVBoxLayout,QLineEdit)
from PyQt5.QtCore import Qt
from dotenv import load_dotenv
import os
load_dotenv()

class Weather_app(QWidget):
    def __init__(self):
        super().__init__()
        self.City_label=QLabel("Enter the City :",self)
        self.city_input=QLineEdit(self)
        self.weather_button=QPushButton("Get Weather",self)
        self.tem_label=QLabel(self)
        self.emoji_label=QLabel(self)
        self.description_label=QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather app")
        vbox=QVBoxLayout()
        vbox.addWidget(self.City_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.weather_button)
        vbox.addWidget(self.tem_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)
        self.setLayout(vbox)

        self.City_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.tem_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)
        
        self.City_label.setObjectName("city_label")
        self.tem_label.setObjectName("temp_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")
        self.city_input.setObjectName("city_input")
        self.weather_button.setObjectName("weather_button")

        self.setStyleSheet(""" 

        QWidget{
            background-color:#1e1e2f;
        }

        QLabel#city_label{
            font-size:40px;
            font-weight:bold;
            color:#ffffff;
            padding:10px;
        }

        QLineEdit#city_input{
            font-size:40px;
            padding:12px;
            border:2px solid #4CAF50;
            border-radius:15px;
            background-color:white;
            color:black;
            margin:10px 25px;
        }

        QPushButton#weather_button{
            font-size:40px;
            font-weight:bold;
            padding:12px;
            border:none;
            border-radius:15px;
            background-color:#4CAF50;
            color:white;
            margin:10px 80px;
        }

        QPushButton#weather_button:hover{
            background-color:#45a049;
        }

        QPushButton#weather_button:pressed{
            background-color:#3d8b40;
        }

        QLabel#temp_label{
            font-size:70px;
            font-weight:bold;
            color:#00e5ff;
            padding-top:20px;
        }

        QLabel#emoji_label{
            font-size:80px;
            font-family:"Segoe UI Emoji";
            padding:10px;
        }

        QLabel#description_label{
            font-size:40px;
            color:#d3d3d3;
            font-style:italic;
            padding-bottom:20px;
        }

        """)

        self.weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        api_key=os.getenv("API_KEY")
        city=self.city_input.text()
        url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        try:
            response=requests.get(url)
            response.raise_for_status()
            data=response.json()
            if data["cod"]==200:
                self.display_weather(data)
        except requests.exceptions.HTTPError:
            match response.status_code:
                case 400:
                    self.display_error("Bad Request\nCheck city name")
                case 401:
                    self.display_error("Invalid API Key")
                case 403:
                    self.display_error("Access Forbidden")
                case 404:
                    self.display_error("City Not Found")
                case 500:
                    self.display_error("Internal Server Error")
                case 502:
                    self.display_error("Bad Gateway")
                case 503:
                    self.display_error("Service Unavailable")
                case 504:
                    self.display_error("Gateway Timeout")
                case _:
                    self.display_error("Unknown Error")

        except requests.exceptions.ConnectionError:
            self.display_error("No internet connection")
        except requests.exceptions.Timeout:
            self.display_error("Request timed out")
        except requests.exceptions.TooManyRedirects:
            self.display_error("Request timed out")
        except requests.exceptions.RequestException:
            self.display_error("Request error")    
    def display_error(self,message):
        self.tem_label.setText("--")
        self.emoji_label.setText("❌")
        self.description_label.setText(message)
    def display_weather(self,data):
        temp=data["main"]["temp"]
        description=data["weather"][0]["description"]
        weather_id=data["weather"][0]["id"]
        emoji = self.get_weather_emoji(weather_id)
        self.tem_label.setText(f"{temp:.0f}℃")
        self.emoji_label.setText(emoji)
        self.description_label.setText(description)

    @staticmethod
    def get_weather_emoji( weather_id):

        if 200 <= weather_id <= 232:
            return "⛈️"     # Thunderstorm
        elif 300 <= weather_id <= 321:
            return "🌦️"     # Drizzle
        elif 500 <= weather_id <= 531:
            return "🌧️"     # Rain
        elif 600 <= weather_id <= 622:
            return "❄️"     # Snow
        elif 701 <= weather_id <= 781:
            return "🌫️"     # Atmosphere / fog
        elif weather_id == 800:
            return "☀️"     # Clear sky
        elif 801 <= weather_id <= 804:
            return "☁️"     # Clouds
        else:
            return "❓"
def main():
    app=QApplication(sys.argv)
    weather_app=Weather_app()
    weather_app.show()
    sys.exit(app.exec_())

if __name__=="__main__":
    main()