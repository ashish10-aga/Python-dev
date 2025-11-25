# SLAB 2: FOR INTERMEDIATE

Advanced Python projects combining multiple technologies and APIs for real-world applications.

## Project 1: Voice-Activated Personal Assistant

### Description
Build an interactive voice assistant that performs tasks like setting reminders, checking weather, and reading news.

### Features
- ✓ Speech recognition (Google Speech-to-Text)
- ✓ Text-to-speech synthesis (pyttsx3)
- ✓ Interactive voice commands
- ✓ Reminder management
- ✓ Real-time weather data
- ✓ News retrieval with voice narration
- ✓ Time and date information

### Installation
```bash
pip install SpeechRecognition pyttsx3 requests pyaudio
```

### API Keys Required
1. **Weather API**: https://openweathermap.org/api
2. **News API**: https://newsapi.org

### Environment Setup
```bash
set WEATHER_API_KEY="your-api-key"
set NEWS_API_KEY="your-api-key"
```

### Usage
```bash
python 1_voice_assistant.py
```

---

## Project 2: Sentiment Analysis Web Application

### Description
Flask web application that analyzes text sentiment and provides polarity/subjectivity scores with visualizations.

### Features
- ✓ TextBlob-based sentiment analysis
- ✓ Polarity scores (-1 to 1)
- ✓ Subjectivity scores (0 to 1)
- ✓ Sentiment classification (Positive, Negative, Neutral)
- ✓ Beautiful responsive UI
- ✓ Real-time analysis
- ✓ Analysis history tracking
- ✓ Statistical visualizations:
  - Polarity distribution
  - Subjectivity trends
  - Sentiment pie chart
  - 2D scatter plot
- ✓ Export analysis as CSV
- ✓ Session management

### Installation
```bash
pip install flask textblob matplotlib seaborn
```

### Usage
```bash
python 2_sentiment_analysis_app.py
```

### Access
Open browser: `http://localhost:5000`

### Features
- Analyze multiple texts
- View analysis history
- Generate visualizations
- Export to CSV
- Clear history
- Real-time statistics

---

## Project 3: Google Gemini Integration

### Description
AI assistant with conversation memory, real-time data retrieval, and advanced NLP capabilities.

### Features
- ✓ Google Gemini API integration
- ✓ Conversation history management
- ✓ Real-time data retrieval:
  - Bitcoin/Ethereum prices
  - Weather information
  - Current events
- ✓ Context-aware responses
- ✓ Session management
- ✓ Load/save conversations
- ✓ Session statistics
- ✓ Multi-turn conversations

### Installation
```bash
pip install google-generativeai requests python-dateutil
```

### API Keys Required
1. **Google Gemini**: https://ai.google.dev/
2. **Weather API** (optional): https://weatherapi.com/

### Environment Setup
```bash
set GOOGLE_API_KEY="your-gemini-api-key"
set WEATHER_API_KEY="your-weather-api-key"
```

### Usage
```bash
python 3_gemini_integration.py
```

### Commands
```
- Type your question (press Enter)
- 'history' to view conversation history
- 'save' to save current session
- 'stats' to view session statistics
- 'load:filename.json' to load previous session
- 'exit' or 'quit' to end session
```

### Example Queries
```
"What is the current price of Bitcoin?"
"What's the weather in Mumbai?"
"Summarize the latest tech news"
"Explain quantum computing"
```

---

## Project 4: Speech to Image Generation

### Description
Generate images from speech input in any language using MonsterAPI and speech recognition.

### Features
- ✓ Multilingual speech recognition:
  - English, Hindi, Spanish, French
  - German, Japanese, Mandarin
- ✓ Speech-to-text conversion
- ✓ Image generation using:
  - MonsterAPI (Stability AI)
  - Hugging Face (alternative)
- ✓ Prompt enhancement for better results
- ✓ Image storage and organization
- ✓ Generation history tracking
- ✓ Export history as JSON

### Installation
```bash
pip install SpeechRecognition requests pyaudio Pillow
```

### Optional API Keys
1. **MonsterAPI**: https://www.monsterapi.ai/
2. **Hugging Face**: https://huggingface.co/

### Environment Setup
```bash
set MONSTER_API_KEY="your-monster-api-key"
set HF_API_TOKEN="your-huggingface-token"
```

### Usage
```bash
python 4_speech_to_image.py
```

### Supported Languages
- en-US (English)
- hi-IN (Hindi)
- es-ES (Spanish)
- fr-FR (French)
- de-DE (German)
- ja-JP (Japanese)
- zh-CN (Mandarin)

### Commands
```
- Speak to generate image
- 'list' to view language options
- 'history' to view generation history
- 'save' to save history
- 'exit' to quit
```

---

## Requirements (Slab 2)

Create `requirements_slab2.txt`:
```
flask==2.3.2
textblob==0.17.1
SpeechRecognition==3.10.0
pyttsx3==2.90
google-generativeai==0.3.0
requests==2.31.0
python-dateutil==2.8.2
seaborn==0.12.2
matplotlib==3.7.1
Pillow==10.0.0
pyaudio==0.2.13
```

Install all at once:
```bash
pip install -r requirements_slab2.txt
```

---

## Getting Started

1. **Navigate to Slab2 directory:**
   ```bash
   cd Slab2_Intermediate
   ```

2. **Set up API keys** (see individual project sections)

3. **Run desired project:**
   ```bash
   python 1_voice_assistant.py
   python 2_sentiment_analysis_app.py
   python 3_gemini_integration.py
   python 4_speech_to_image.py
   ```

---

## Learning Outcomes

### Voice Assistant
- Speech recognition implementation
- API integration (Weather, News)
- Event handling and reminders
- Voice synthesis technology

### Sentiment Analysis
- Web framework (Flask)
- NLP concepts and implementation
- Data visualization
- Frontend development

### Gemini Integration
- Large Language Model (LLM) API usage
- Conversation management
- Real-time data integration
- Session persistence

### Speech to Image
- Audio processing
- Multilingual support
- Image generation APIs
- File management

---

## Troubleshooting

### Microphone Issues
- Install pyaudio: `pip install pipwin && pipwin install pyaudio`
- Check microphone is enabled in system settings

### API Key Issues
- Verify keys are correctly set in environment
- Check API rate limits
- Ensure API accounts are active

### Flask Port Already in Use
```bash
# Use different port
python -c "from sentiment_analysis_app import app; app.run(port=5001)"
```

### Image Generation Issues
- Check API credits
- Verify prompt quality
- Install PIL: `pip install Pillow`

---

## API Documentation References

- Google Gemini: https://ai.google.dev/tutorials/python_quickstart
- TextBlob: https://textblob.readthedocs.io/
- Flask: https://flask.palletsprojects.com/
- SpeechRecognition: https://github.com/Uberi/speech_recognition

---

## Next Steps

After completing Slab 2, explore advanced topics:
- Deep learning (TensorFlow, PyTorch)
- Web scraping and automation
- Database design and SQL
- Docker containerization
- Cloud deployment (AWS, GCP, Azure)

---

## Support

For issues or questions:
1. Check the code comments and docstrings
2. Review error messages
3. Verify API keys are set correctly
4. Check microphone/audio permissions
5. Refer to official API documentation

---

## Project Complexity

| Project | Difficulty | Time | Skills Required |
|---------|-----------|------|-----------------|
| Voice Assistant | ⭐⭐⭐ | 2-3 hrs | APIs, Audio, Python |
| Sentiment Analysis | ⭐⭐⭐⭐ | 3-4 hrs | Web Dev, NLP, UI/UX |
| Gemini Integration | ⭐⭐⭐⭐ | 3-4 hrs | LLM APIs, JSON, Advanced Python |
| Speech to Image | ⭐⭐⭐⭐⭐ | 4-5 hrs | Audio, Image APIs, Multilingual |

