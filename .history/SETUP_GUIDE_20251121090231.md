# Main Project Setup Guide

## Project Structure

```
internship/
├── Slab1_Beginners/
│   ├── 1_data_analysis.py
│   ├── 2_linear_regression.py
│   ├── 3_matrix_operations_tool.py
│   ├── README.md
│   └── requirements.txt
│
└── Slab2_Intermediate/
    ├── 1_voice_assistant.py
    ├── 2_sentiment_analysis_app.py
    ├── 3_gemini_integration.py
    ├── 4_speech_to_image.py
    ├── sentiment_app_html_template.py
    ├── templates/
    │   └── index.html
    ├── README.md
    └── requirements.txt
```

## Quick Start

### Slab 1 (Beginners)

**Install dependencies:**
```bash
cd Slab1_Beginners
pip install -r requirements.txt
```

**Run projects:**
```bash
# Data Analysis
python 1_data_analysis.py

# House Price Prediction
python 2_linear_regression.py

# Matrix Operations
python 3_matrix_operations_tool.py
```

### Slab 2 (Intermediate)

**Install dependencies:**
```bash
cd Slab2_Intermediate
pip install -r requirements.txt
```

**Set up API keys:**
```bash
# Windows CMD
set GOOGLE_API_KEY="your-key"
set WEATHER_API_KEY="your-key"
set MONSTER_API_KEY="your-key"
set HF_API_TOKEN="your-token"

# Windows PowerShell
$env:GOOGLE_API_KEY="your-key"
$env:WEATHER_API_KEY="your-key"
$env:MONSTER_API_KEY="your-key"
$env:HF_API_TOKEN="your-token"

# Linux/Mac
export GOOGLE_API_KEY="your-key"
export WEATHER_API_KEY="your-key"
export MONSTER_API_KEY="your-key"
export HF_API_TOKEN="your-token"
```

**Run projects:**
```bash
# Voice Assistant
python 1_voice_assistant.py

# Sentiment Analysis Web App
python 2_sentiment_analysis_app.py
# Then open: http://localhost:5000

# Gemini Integration
python 3_gemini_integration.py

# Speech to Image
python 4_speech_to_image.py
```

## API Keys & Setup

### Free API Keys

1. **Google Gemini API** (Free tier available)
   - Go to: https://ai.google.dev/
   - Click "Get API Key"
   - Create new API key
   - Free limit: 60 requests per minute

2. **OpenWeatherMap** (Free tier)
   - Go to: https://openweathermap.org/api
   - Sign up for free account
   - Create API key
   - Free limit: 60 calls/minute

3. **NewsAPI** (Free tier)
   - Go to: https://newsapi.org/
   - Sign up for free
   - Get API key
   - Free limit: 100 requests/day

4. **Hugging Face** (Free tier)
   - Go to: https://huggingface.co/
   - Create account
   - Go to settings > Access Tokens
   - Create new token
   - Free limit: Varies by model

5. **MonsterAPI** (Free trial)
   - Go to: https://www.monsterapi.ai/
   - Sign up
   - Get API key from dashboard

## Troubleshooting

### Python Version
Ensure Python 3.8 or higher:
```bash
python --version
```

### Virtual Environment (Recommended)
```bash
# Create
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Deactivate
deactivate
```

### Common Issues

**Issue: No module named 'X'**
```bash
pip install X
```

**Issue: Microphone not detected**
- Install: `pip install pipwin`
- Then: `pipwin install pyaudio`

**Issue: Speech recognition not working**
- Check internet connection (uses Google API)
- Check microphone is enabled
- Check system audio settings

**Issue: Flask port in use**
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill process (Windows)
taskkill /PID <process_id> /F

# Or use different port in app.run(port=5001)
```

## Learning Path

### Week 1: Slab 1
- Day 1-2: Data Analysis
- Day 3-4: Linear Regression
- Day 5: Matrix Operations

### Week 2: Slab 2
- Day 1-2: Voice Assistant
- Day 3-4: Sentiment Analysis
- Day 5: Gemini Integration

### Week 3: Slab 2 (Continued)
- Day 1-2: Speech to Image
- Day 3-5: Review & Enhancement

## Enhancement Ideas

### Slab 1
- Add more visualizations
- Implement cross-validation
- Add more matrix operations
- Create interactive dashboards

### Slab 2
- Add database (SQLite/PostgreSQL)
- Deploy web app to cloud
- Add user authentication
- Implement caching
- Add more AI features

## Resources

- Python Docs: https://docs.python.org/3/
- Pandas: https://pandas.pydata.org/docs/
- Scikit-learn: https://scikit-learn.org/stable/documentation.html
- Flask: https://flask.palletsprojects.com/
- NumPy: https://numpy.org/doc/
- Google AI: https://ai.google.dev/

## Success Checklist

### Slab 1
- [ ] Data Analysis produces visualizations
- [ ] Regression model shows R² > 0.85
- [ ] Matrix tool handles all operations
- [ ] All files documented with comments

### Slab 2
- [ ] Voice Assistant responds to commands
- [ ] Sentiment Analysis web app runs
- [ ] Gemini responds with real-time data
- [ ] Speech to Image generates images
- [ ] All APIs properly configured
- [ ] Error handling implemented

## Next Steps

After completion:
1. Deploy projects to cloud (Heroku, AWS, GCP)
2. Add unit tests
3. Implement CI/CD
4. Create mobile app versions
5. Add more advanced features
6. Contribute to open source

