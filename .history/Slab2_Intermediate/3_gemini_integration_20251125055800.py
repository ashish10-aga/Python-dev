"""
Google Gemini Integration with Conversation History and Real-time Data Retrieval
Features:
- Conversation history management
- Integration with Google Generative AI API
- Real-time data retrieval using Google Search API
- Answer real-time queries like Bitcoin price, weather, etc.
"""

import google.generativeai as genai
import os
import json
import datetime
from typing import Optional, List, Dict
from dateutil import parser as date_parser
import requests
from urllib.parse import quote

class GeminiAssistant:
    """Google Gemini Assistant with Conversation History and Real-time Data"""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize Gemini Assistant"""
        # Get API key from environment or parameter
        self.api_key = api_key or os.getenv('GOOGLE_API_KEY')
        
        if not self.api_key:
            print("⚠ ERROR: Google API key not found!")
            print("Set it using:")
            print('  set GOOGLE_API_KEY="your-api-key"')
            print("or pass it to the constructor")
            return
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        
        # Initialize model
        self.model = genai.GenerativeModel('gemini-pro')
        
        # Conversation history
        self.conversation_history = []
        
        # Session data
        self.session_info = {
            'created_at': datetime.datetime.now().isoformat(),
            'messages_count': 0,
            'total_tokens_used': 0
        }
        
        print("✓ Gemini Assistant initialized successfully!")
        print(f"  Model: gemini-pro")
        print(f"  Session started: {self.session_info['created_at']}\n")
    
    def add_to_history(self, role: str, content: str):
        """Add message to conversation history"""
        message = {
            'role': role,
            'content': content,
            'timestamp': datetime.datetime.now().isoformat()
        }
        self.conversation_history.append(message)
        self.session_info['messages_count'] += 1
    
    def get_conversation_context(self) -> str:
        """Build conversation context from history"""
        context = ""
        for msg in self.conversation_history[-10:]:  # Last 10 messages
            role = "You" if msg['role'] == 'user' else "Assistant"
            context += f"{role}: {msg['content']}\n\n"
        return context
    
    def search_real_time_data(self, query: str) -> Optional[str]:
        """Search real-time data using Google Search API"""
        try:
            # Note: You would need to use a proper search API
            # This is a placeholder demonstrating the concept
            
            # Check for specific real-time queries
            if 'bitcoin' in query.lower() or 'btc' in query.lower():
                return self.get_crypto_price('bitcoin')
            elif 'ethereum' in query.lower() or 'eth' in query.lower():
                return self.get_crypto_price('ethereum')
            elif 'weather' in query.lower() and 'mumbai' in query.lower():
                return self.get_weather('Mumbai')
            elif 'weather' in query.lower():
                # Extract city name
                words = query.lower().split()
                if 'in' in words:
                    idx = words.index('in')
                    if idx + 1 < len(words):
                        city = ' '.join(words[idx+1:])
                        return self.get_weather(city)
            
            return None
        
        except Exception as e:
            print(f"Error fetching real-time data: {e}")
            return None
    
    def get_crypto_price(self, crypto: str) -> str:
        """Get cryptocurrency price"""
        try:
            url = f"https://api.coingecko.com/api/v3/simple/price?ids={crypto}&vs_currencies=usd&include_market_cap=true&include_24hr_vol=true&include_24hr_change=true"
            response = requests.get(url, timeout=5)
            data = response.json()
            
            if crypto in data:
                price_data = data[crypto]
                usd_price = price_data.get('usd', 'N/A')
                change_24h = price_data.get('usd_24h_change', 'N/A')
                market_cap = price_data.get('usd_market_cap', 'N/A')
                
                result = f"Current {crypto.capitalize()} Price: ${usd_price:,.2f}\n"
                result += f"24h Change: {change_24h:.2f}%\n"
                result += f"Market Cap: ${market_cap:,.0f}" if isinstance(market_cap, (int, float)) else f"Market Cap: {market_cap}"
                
                return result
        except Exception as e:
            print(f"Error fetching crypto price: {e}")
        
        return None
    
    def get_weather(self, city: str) -> Optional[str]:
        """Get weather information"""
        try:
            # Using weatherapi.com (free tier available)
            # Alternative: Use OpenWeatherMap with your API key
            
            api_key = os.getenv('WEATHER_API_KEY')
            if not api_key:
                return "Weather API key not configured. Please set WEATHER_API_KEY environment variable."
            url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}&aqi=yes"
            
            response = requests.get(url, timeout=5)
            data = response.json()
            
            if 'current' in data:
                current = data['current']
                location = data['location']
                
                result = f"Weather in {location['name']}, {location['country']}:\n"
                result += f"Temperature: {current['temp_c']}°C ({current['temp_f']}°F)\n"
                result += f"Condition: {current['condition']['text']}\n"
                result += f"Humidity: {current['humidity']}%\n"
                result += f"Wind Speed: {current['wind_kph']} km/h"
                
                return result
        except Exception as e:
            print(f"Error fetching weather: {e}")
        
        return None
    
    def generate_response(self, user_input: str, use_real_time_data: bool = True) -> str:
        """Generate response using Gemini with optional real-time data"""
        try:
            # Add user input to history
            self.add_to_history('user', user_input)
            
            # Check for real-time data needs
            real_time_context = ""
            if use_real_time_data:
                real_time_data = self.search_real_time_data(user_input)
                if real_time_data:
                    real_time_context = f"\n[Real-time Data Retrieved]:\n{real_time_data}\n"
                    print(f"\n📡 Real-time Data: {real_time_data}\n")
            
            # Build context from conversation history
            conversation_context = self.get_conversation_context()
            
            # Create enhanced prompt
            system_prompt = """You are a helpful and knowledgeable AI assistant. 
You have access to the conversation history below and real-time data when available.
Provide accurate, concise, and helpful responses.
Remember previous context in the conversation."""
            
            enhanced_input = f"""
{system_prompt}

Conversation History:
{conversation_context}

{real_time_context}

User: {user_input}

Provide a helpful response:"""
            
            # Generate response
            response = self.model.generate_content(enhanced_input)
            assistant_response = response.text
            
            # Add to history
            self.add_to_history('assistant', assistant_response)
            
            return assistant_response
        
        except Exception as e:
            error_msg = f"Error generating response: {str(e)}"
            print(f"✗ {error_msg}")
            return error_msg
    
    def chat(self, user_input: str) -> str:
        """Chat interface"""
        return self.generate_response(user_input)
    
    def view_history(self):
        """Display conversation history"""
        print("\n" + "="*60)
        print("CONVERSATION HISTORY")
        print("="*60 + "\n")
        
        if not self.conversation_history:
            print("No messages in history")
            return
        
        for msg in self.conversation_history:
            role = "👤 You" if msg['role'] == 'user' else "🤖 Assistant"
            timestamp = msg['timestamp']
            content = msg['content']
            
            print(f"{role} [{timestamp}]:")
            print(f"{content}\n")
    
    def save_session(self, filename: Optional[str] = None):
        """Save conversation session"""
        if filename is None:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"gemini_session_{timestamp}.json"
        
        try:
            session_data = {
                'info': self.session_info,
                'history': self.conversation_history
            }
            
            with open(filename, 'w') as f:
                json.dump(session_data, f, indent=2)
            
            print(f"✓ Session saved to {filename}")
        except Exception as e:
            print(f"✗ Error saving session: {e}")
    
    def load_session(self, filename: str):
        """Load previous session"""
        try:
            with open(filename, 'r') as f:
                session_data = json.load(f)
            
            self.session_info = session_data['info']
            self.conversation_history = session_data['history']
            
            print(f"✓ Session loaded from {filename}")
            print(f"  Messages: {self.session_info['messages_count']}")
            print(f"  Created: {self.session_info['created_at']}")
        except Exception as e:
            print(f"✗ Error loading session: {e}")
    
    def get_session_stats(self):
        """Get session statistics"""
        print("\n" + "="*60)
        print("SESSION STATISTICS")
        print("="*60)
        print(f"\nSession Created: {self.session_info['created_at']}")
        print(f"Total Messages: {self.session_info['messages_count']}")
        print(f"User Messages: {sum(1 for msg in self.conversation_history if msg['role'] == 'user')}")
        print(f"Assistant Messages: {sum(1 for msg in self.conversation_history if msg['role'] == 'assistant')}")
        
        if self.conversation_history:
            first_msg_time = date_parser.parse(self.conversation_history[0]['timestamp'])
            last_msg_time = date_parser.parse(self.conversation_history[-1]['timestamp'])
            duration = last_msg_time - first_msg_time
            print(f"Conversation Duration: {duration}")

def main():
    """Main function"""
    print("╔════════════════════════════════════════════════════════╗")
    print("║   Google Gemini Integration with Real-time Data        ║")
    print("╚════════════════════════════════════════════════════════╝\n")
    
    print("⚠ SETUP REQUIRED:")
    print("1. Install required package:")
    print("   pip install google-generativeai requests python-dateutil")
    print()
    print("2. Get API Keys:")
    print("   - Gemini: https://ai.google.dev/")
    print("   - Weather (optional): https://weatherapi.com/")
    print()
    print("3. Set environment variables:")
    print('   set GOOGLE_API_KEY="your-gemini-api-key"')
    print('   set WEATHER_API_KEY="your-weather-api-key"')
    print()
    print("4. Commands:")
    print("   - Type your question (press Enter)")
    print("   - 'history' to view conversation history")
    print("   - 'save' to save current session")
    print("   - 'stats' to view session statistics")
    print("   - 'exit' or 'quit' to end session")
    print("="*60 + "\n")
    
    # Initialize assistant
    api_key = os.getenv('GOOGLE_API_KEY')
    if not api_key:
        print("✗ Please set GOOGLE_API_KEY environment variable")
        return
    
    assistant = GeminiAssistant(api_key)
    
    # Interactive chat loop
    while True:
        try:
            user_input = input("\n🎯 You: ").strip()
            
            if not user_input:
                continue
            
            # Handle special commands
            if user_input.lower() == 'exit' or user_input.lower() == 'quit':
                print("\n✓ Goodbye!")
                assistant.save_session()
                break
            
            elif user_input.lower() == 'history':
                assistant.view_history()
                continue
            
            elif user_input.lower() == 'stats':
                assistant.get_session_stats()
                continue
            
            elif user_input.lower() == 'save':
                assistant.save_session()
                continue
            
            elif user_input.lower().startswith('load:'):
                filename = user_input[5:].strip()
                assistant.load_session(filename)
                continue
            
            # Regular chat
            print("\n🤖 Assistant: ", end="")
            response = assistant.generate_response(user_input)
            print(response)
        
        except KeyboardInterrupt:
            print("\n\n✓ Session interrupted. Saving...")
            assistant.save_session()
            break
        except Exception as e:
            print(f"\n✗ Error: {e}")

if __name__ == "__main__":
    main()
