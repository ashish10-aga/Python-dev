"""
Voice-Activated Personal Assistant
Features:
- Setting reminders
- Checking weather
- Reading news headlines
- Voice recognition and text-to-speech
"""

import speech_recognition as sr
import pyttsx3
import datetime
import requests
import json
from typing import Optional
import re
import os

class VoiceAssistant:
    """Voice-Activated Personal Assistant"""
    
    def __init__(self):
        # Initialize text-to-speech engine
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)
        self.engine.setProperty('volume', 1.0)
        
        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        
        # Storage for reminders
        self.reminders = []
        
        # API keys and endpoints
        self.weather_api_key = "YOUR_WEATHER_API_KEY"  # Get from openweathermap.org
        self.news_api_key = "YOUR_NEWS_API_KEY"  # Get from newsapi.org
        
        self.running = False
        
        print("✓ Voice Assistant initialized!")
        print("Supported commands:")
        print("  - 'reminder' or 'set reminder'")
        print("  - 'weather' or 'check weather'")
        print("  - 'news' or 'read news'")
        print("  - 'time' or 'what time is it'")
        print("  - 'stop' or 'exit'\n")
    
    def speak(self, text: str):
        """Convert text to speech"""
        print(f"Assistant: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self, timeout: int = 10) -> Optional[str]:
        """Listen to user voice input"""
        try:
            with sr.Microphone() as source:
                print("\n🎤 Listening...")
                self.recognizer.adjust_for_ambient_noise(source)
                audio = self.recognizer.listen(source, timeout=timeout)
            
            text = self.recognizer.recognize_google(audio)
            print(f"You: {text}")
            return text.lower()
        
        except sr.UnknownValueError:
            print("✗ Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"✗ Error with speech recognition: {e}")
            return None
        except Exception as e:
            print(f"✗ Error: {e}")
            return None
    
    def set_reminder(self, reminder_text: str, time_str: Optional[str] = None):
        """Set a reminder"""
        try:
            reminder = {
                'text': reminder_text,
                'time': time_str or datetime.datetime.now().isoformat(),
                'created_at': datetime.datetime.now().isoformat()
            }
            self.reminders.append(reminder)
            
            message = f"Reminder set: {reminder_text}"
            if time_str:
                message += f" at {time_str}"
            
            self.speak(message)
            print(f"✓ {message}")
        
        except Exception as e:
            self.speak(f"Error setting reminder: {str(e)}")
            print(f"✗ Error: {e}")
    
    def get_weather(self, city: str = "London") -> Optional[dict]:
        """Get weather information"""
        try:
            if self.weather_api_key == "YOUR_WEATHER_API_KEY":
                self.speak(f"Please set your weather API key to check weather in {city}")
                return None
            
            url = f"https://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': city,
                'appid': self.weather_api_key,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            if response.status_code == 200:
                weather = {
                    'city': data['name'],
                    'temperature': data['main']['temp'],
                    'description': data['weather'][0]['description'],
                    'humidity': data['main']['humidity'],
                    'pressure': data['main']['pressure']
                }
                
                message = (f"Weather in {weather['city']}: "
                          f"{weather['temperature']}°C, "
                          f"{weather['description'].capitalize()}, "
                          f"Humidity: {weather['humidity']}%")
                
                self.speak(message)
                print(f"✓ {message}")
                return weather
            else:
                error_msg = f"Could not find weather for {city}"
                self.speak(error_msg)
                return None
        
        except Exception as e:
            error_msg = f"Error fetching weather: {str(e)}"
            self.speak(error_msg)
            print(f"✗ {error_msg}")
            return None
    
    def get_news(self, category: str = "general") -> Optional[list]:
        """Get latest news headlines"""
        try:
            if self.news_api_key == "YOUR_NEWS_API_KEY":
                self.speak("Please set your news API key to read news")
                return None
            
            url = f"https://newsapi.org/v2/top-headlines"
            params = {
                'category': category,
                'language': 'en',
                'apiKey': self.news_api_key,
                'pageSize': 5
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            if response.status_code == 200 and data['totalResults'] > 0:
                articles = data['articles']
                
                message = f"Here are the top {len(articles)} news headlines:"
                self.speak(message)
                print(f"\n✓ {message}\n")
                
                for i, article in enumerate(articles, 1):
                    headline = article['title']
                    print(f"{i}. {headline}")
                    print(f"   Source: {article['source']['name']}\n")
                    
                    # Read first 3 headlines
                    if i <= 3:
                        self.speak(f"Headline {i}: {headline}")
                
                return articles
            else:
                self.speak(f"Could not fetch {category} news")
                return None
        
        except Exception as e:
            error_msg = f"Error fetching news: {str(e)}"
            self.speak(error_msg)
            print(f"✗ {error_msg}")
            return None
    
    def get_time(self):
        """Get current time"""
        now = datetime.datetime.now()
        time_str = now.strftime("%H:%M:%S")
        date_str = now.strftime("%A, %B %d, %Y")
        
        message = f"Current time is {time_str}, {date_str}"
        self.speak(message)
        print(f"✓ {message}")
    
    def view_reminders(self):
        """View all reminders"""
        if not self.reminders:
            self.speak("No reminders set")
            print("✗ No reminders set")
            return
        
        print("\n" + "="*60)
        print("YOUR REMINDERS")
        print("="*60)
        
        for i, reminder in enumerate(self.reminders, 1):
            print(f"{i}. {reminder['text']}")
            if reminder['time']:
                print(f"   Time: {reminder['time']}")
            print(f"   Created: {reminder['created_at']}\n")
        
        self.speak(f"You have {len(self.reminders)} reminders")
    
    def process_command(self, command: str) -> bool:
        """Process voice command"""
        try:
            # Reminder commands
            if 'reminder' in command or 'remind' in command:
                if 'set' in command or 'create' in command:
                    # Extract reminder text
                    patterns = [
                        r'(?:set|create)\s+(?:a\s+)?reminder\s+(?:to\s+)?(?:for\s+)?(.+?)(?:\s+at\s+|$)',
                        r'remind\s+me\s+(?:to\s+)?(.+?)(?:\s+at\s+|$)'
                    ]
                    
                    for pattern in patterns:
                        match = re.search(pattern, command)
                        if match:
                            reminder_text = match.group(1)
                            self.set_reminder(reminder_text)
                            return True
                    
                    self.speak("What would you like to be reminded about?")
                
                elif 'view' in command or 'show' in command or 'list' in command:
                    self.view_reminders()
                    return True
            
            # Weather commands
            elif 'weather' in command or 'temperature' in command:
                city = "London"
                
                # Try to extract city name
                patterns = [
                    r'(?:weather|temperature)\s+(?:in|for)\s+(\w+)',
                    r'(?:what\'s|whats)\s+(?:the\s+)?weather\s+(?:in|for)\s+(\w+)'
                ]
                
                for pattern in patterns:
                    match = re.search(pattern, command)
                    if match:
                        city = match.group(1)
                        break
                
                self.get_weather(city)
                return True
            
            # News commands
            elif 'news' in command or 'headline' in command:
                category = "general"
                
                if 'technology' in command or 'tech' in command:
                    category = "technology"
                elif 'business' in command:
                    category = "business"
                elif 'sports' in command:
                    category = "sports"
                elif 'health' in command:
                    category = "health"
                
                self.get_news(category)
                return True
            
            # Time commands
            elif 'time' in command or 'date' in command or 'what is it' in command:
                self.get_time()
                return True
            
            # Stop/Exit commands
            elif 'stop' in command or 'exit' in command or 'quit' in command:
                self.speak("Goodbye!")
                print("✓ Thank you for using Voice Assistant!")
                return False
            
            else:
                self.speak("I did not understand that command. Please try again.")
                return True
        
        except Exception as e:
            print(f"✗ Error processing command: {e}")
            return True
    
    def run(self):
        """Main loop for voice assistant"""
        self.speak("Hello! I am your personal voice assistant.")
        self.running = True
        
        while self.running:
            command = self.listen()
            if command:
                self.running = self.process_command(command)
            else:
                # If listening fails, give user option to try again or exit
                print("Try again or say 'exit' to quit")

def main():
    """Main function"""
    print("╔════════════════════════════════════════════════════════╗")
    print("║   Voice-Activated Personal Assistant                  ║")
    print("╚════════════════════════════════════════════════════════╝\n")
    
    print("⚠ SETUP REQUIRED:")
    print("1. Install required packages:")
    print("   pip install SpeechRecognition pyttsx3 requests pyaudio")
    print()
    print("2. Get API Keys:")
    print("   - Weather: https://openweathermap.org/api")
    print("   - News: https://newsapi.org")
    print()
    print("3. Update API keys in the script")
    print("="*60 + "\n")
    
    assistant = VoiceAssistant()
    assistant.run()

if __name__ == "__main__":
    main()
