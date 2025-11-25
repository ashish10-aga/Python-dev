# 🎓 Complete Internship Project Suite

Complete implementation of **Slab 1 (Beginners)** and **Slab 2 (Intermediate)** Python projects covering data science, machine learning, web development, and AI integration.

## 📋 Project Overview

### Slab 1: For Beginners ⭐⭐
Three foundational projects focusing on data manipulation, machine learning basics, and numerical computing.

### Slab 2: For Intermediate ⭐⭐⭐⭐
Four advanced projects combining multiple technologies including voice recognition, NLP, web frameworks, and AI APIs.

---

## 🚀 Quick Navigation

### Slab 1 Projects
| # | Project | Status | Difficulty |
|---|---------|--------|-----------|
| 1 | [Data Analysis with Pandas & Matplotlib](./Slab1_Beginners/1_data_analysis.py) | ✅ Complete | ⭐⭐ |
| 2 | [Linear Regression (House Prices)](./Slab1_Beginners/2_linear_regression.py) | ✅ Complete | ⭐⭐ |
| 3 | [Matrix Operations Tool](./Slab1_Beginners/3_matrix_operations_tool.py) | ✅ Complete | ⭐⭐ |

### Slab 2 Projects
| # | Project | Status | Difficulty |
|---|---------|--------|-----------|
| 1 | [Voice-Activated Assistant](./Slab2_Intermediate/1_voice_assistant.py) | ✅ Complete | ⭐⭐⭐ |
| 2 | [Sentiment Analysis Web App](./Slab2_Intermediate/2_sentiment_analysis_app.py) | ✅ Complete | ⭐⭐⭐⭐ |
| 3 | [Google Gemini Integration](./Slab2_Intermediate/3_gemini_integration.py) | ✅ Complete | ⭐⭐⭐⭐ |
| 4 | [Speech to Image Generation](./Slab2_Intermediate/4_speech_to_image.py) | ✅ Complete | ⭐⭐⭐⭐⭐ |

---

## 💾 Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Git

### Global Setup
```bash
# Clone or download repository
cd c:\Users\ashis\Desktop\internship

# Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate

# View setup guide
type SETUP_GUIDE.md
```

### Slab 1 Setup
```bash
cd Slab1_Beginners
pip install -r requirements.txt
```

### Slab 2 Setup
```bash
cd Slab2_Intermediate
pip install -r requirements.txt

# Configure API keys
set GOOGLE_API_KEY="your-key"
set WEATHER_API_KEY="your-key"
set MONSTER_API_KEY="your-key"
```

---

## 📚 Detailed Project Information

### Slab 1: For Beginners

#### Project 1: Data Analysis with Pandas & Matplotlib
**Topics:** Data loading, exploration, visualization, statistical analysis

```bash
cd Slab1_Beginners
python 1_data_analysis.py
```

**Features:**
- Load and explore datasets
- Calculate statistics (mean, median, std)
- Create 6+ visualization types
- Generate insights automatically
- Export high-quality charts

**Output:**
- Console statistics
- PNG visualization file
- Correlation heatmap
- Performance metrics

---

#### Project 2: Linear Regression for House Price Prediction
**Topics:** Machine learning, data preprocessing, model training, evaluation

```bash
cd Slab1_Beginners
python 2_linear_regression.py
```

**Features:**
- Data preprocessing & encoding
- Exploratory data analysis
- Train/test split
- Feature scaling
- Model evaluation (MAE, RMSE, R²)
- Interactive predictions

**Output:**
- Correlation matrix heatmap
- Prediction vs actual plots
- Model coefficients
- Performance metrics

---

#### Project 3: Matrix Operations Tool
**Topics:** Linear algebra, NumPy, mathematical operations

```bash
cd Slab1_Beginners
python 3_matrix_operations_tool.py
```

**Features:**
- Interactive menu system
- 11+ matrix operations
- Operation history tracking
- Matrix storage
- Formatted output

**Operations:**
- Addition, Subtraction, Multiplication
- Transpose, Determinant, Inverse
- Eigenvalues & Eigenvectors
- QR Decomposition, SVD
- Scalar Multiplication

---

### Slab 2: For Intermediate

#### Project 1: Voice-Activated Personal Assistant
**Topics:** Speech recognition, text-to-speech, API integration, state management

```bash
cd Slab2_Intermediate
python 1_voice_assistant.py
```

**Features:**
- Multilingual speech recognition
- Voice output (pyttsx3)
- Set and manage reminders
- Real-time weather
- News headlines
- Interactive commands

**APIs Used:**
- Google Speech-to-Text
- OpenWeatherMap
- NewsAPI

---

#### Project 2: Sentiment Analysis Web Application
**Topics:** Flask, NLP, web UI, data visualization, real-time processing

```bash
cd Slab2_Intermediate
python 2_sentiment_analysis_app.py
# Then open: http://localhost:5000
```

**Features:**
- Real-time sentiment analysis
- Polarity (-1 to 1) and subjectivity (0 to 1) scores
- Beautiful responsive UI
- Analysis history
- 4-chart visualization dashboard
- Export to CSV
- Session management

**Technology:**
- Flask web framework
- TextBlob NLP library
- Matplotlib/Seaborn visualization
- Bootstrap styling

---

#### Project 3: Google Gemini Integration
**Topics:** LLM APIs, conversation management, real-time data, context awareness

```bash
cd Slab2_Intermediate
python 3_gemini_integration.py
```

**Features:**
- Integration with Google Gemini Pro
- Conversation history (memory)
- Real-time data retrieval:
  - Cryptocurrency prices
  - Weather information
  - Current events
- Session persistence
- Statistics tracking

**Commands:**
```
- Type your question
- 'history' view conversation
- 'stats' see session stats
- 'save' save conversation
- 'exit' quit session
```

---

#### Project 4: Speech to Image Generation
**Topics:** Audio processing, multilingual support, image APIs, file management

```bash
cd Slab2_Intermediate
python 4_speech_to_image.py
```

**Features:**
- Multilingual speech input (7+ languages)
- Speech-to-text conversion
- Image generation via:
  - MonsterAPI (Stability AI)
  - Hugging Face (alternative)
- Prompt enhancement
- Image storage & organization
- Generation history

**Supported Languages:**
- English, Hindi, Spanish, French
- German, Japanese, Mandarin

---

## 📊 Technology Stack

### Slab 1
| Technology | Purpose |
|-----------|---------|
| **Pandas** | Data manipulation & analysis |
| **NumPy** | Numerical computing |
| **Scikit-learn** | Machine learning |
| **Matplotlib** | Data visualization |
| **Seaborn** | Statistical visualization |

### Slab 2
| Technology | Purpose |
|-----------|---------|
| **Flask** | Web framework |
| **TextBlob** | NLP & sentiment analysis |
| **SpeechRecognition** | Speech-to-text |
| **pyttsx3** | Text-to-speech |
| **google-generativeai** | Gemini API |
| **Requests** | HTTP library |
| **Matplotlib** | Data visualization |
| **Pillow** | Image processing |

---

## 🔑 API Keys Required

### Free Tier APIs

1. **Google Gemini** (Free)
   - Link: https://ai.google.dev/
   - Limit: 60 requests/minute
   - Setup: 2 minutes

2. **OpenWeatherMap** (Free)
   - Link: https://openweathermap.org/api
   - Limit: 60 calls/minute
   - Setup: 5 minutes

3. **NewsAPI** (Free)
   - Link: https://newsapi.org/
   - Limit: 100 requests/day
   - Setup: 2 minutes

4. **Hugging Face** (Free)
   - Link: https://huggingface.co/
   - Limit: Varies by model
   - Setup: 3 minutes

5. **MonsterAPI** (Free trial)
   - Link: https://www.monsterapi.ai/
   - Credits: Included in trial
   - Setup: 5 minutes

---

## 📖 Learning Path

### Week 1: Slab 1
```
Day 1-2: Data Analysis Project
   └─ Learn: Pandas, Matplotlib, EDA
   
Day 3-4: Regression Project
   └─ Learn: ML workflow, Scikit-learn, model evaluation
   
Day 5: Matrix Operations
   └─ Learn: Linear algebra, NumPy advanced operations
```

### Week 2-3: Slab 2
```
Day 1-2: Voice Assistant
   └─ Learn: APIs, speech recognition, state management
   
Day 3-4: Sentiment Analysis
   └─ Learn: Flask, NLP, web development, UI/UX
   
Day 5: Gemini Integration
   └─ Learn: LLM APIs, real-time data, conversation flow
   
Day 6-7: Speech to Image
   └─ Learn: Audio processing, image generation, multilingual support
```

---

## 🐛 Troubleshooting

### Common Issues & Solutions

**Import Error: No module named 'X'**
```bash
pip install X
pip install -r requirements.txt
```

**Microphone not detected**
```bash
pip install pipwin
pipwin install pyaudio
```

**Flask port 5000 already in use**
```bash
# Change port in app.run(port=5001)
# Or kill process on port 5000
```

**API Key not working**
- Verify key is set in environment
- Check API rate limits
- Ensure API account is active

**Speech recognition failing**
- Check internet connection
- Verify microphone is enabled
- Check audio input devices

---

## 📈 Expected Outputs

### Slab 1
- **Data Analysis:** PNG visualization file with 6 charts
- **Regression:** Correlation heatmap + prediction plots
- **Matrix Tool:** Interactive menu with operation results

### Slab 2
- **Voice Assistant:** Voice responses + reminder management
- **Sentiment App:** Web UI at localhost:5000 with real-time analysis
- **Gemini Integration:** Conversation history with real-time data
- **Speech to Image:** Generated images in `generated_images/` folder

---

## 🎯 Success Criteria

### Slab 1 Complete When:
- ✅ All 3 projects run without errors
- ✅ Data analysis produces visualizations
- ✅ Regression model achieves R² > 0.80
- ✅ Matrix tool handles all 11 operations

### Slab 2 Complete When:
- ✅ All 4 projects are functional
- ✅ Voice assistant responds to commands
- ✅ Web app loads and analyzes text
- ✅ Gemini provides real-time responses
- ✅ Images generated from speech
- ✅ All APIs configured correctly

---

## 🚀 Next Steps & Enhancements

### Immediate
1. Complete all projects
2. Test each project thoroughly
3. Understand code logic
4. Document your learnings

### Enhancement Ideas
- Add database persistence (SQLite/PostgreSQL)
- Deploy web apps to cloud (Heroku, AWS)
- Add user authentication
- Implement caching for APIs
- Create mobile app versions
- Write unit tests
- Add logging

### Advanced Topics
- Docker containerization
- Kubernetes orchestration
- CI/CD pipelines
- Microservices architecture
- GraphQL APIs
- Real-time WebSockets

---

## 📚 Resources

### Documentation
- [Python Official Docs](https://docs.python.org/3/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Scikit-learn Guide](https://scikit-learn.org/stable/documentation.html)
- [Flask Tutorial](https://flask.palletsprojects.com/)
- [NumPy Docs](https://numpy.org/doc/)
- [Google AI Studio](https://ai.google.dev/)

### Dataset Sources
- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [UCI Machine Learning](https://archive.ics.uci.edu/)
- [Google Dataset Search](https://datasetsearch.research.google.com/)

### Learning Resources
- [Real Python](https://realpython.com/)
- [DataCamp](https://www.datacamp.com/)
- [Coursera](https://www.coursera.org/)
- [YouTube Tutorials](https://www.youtube.com/)

---

## 📝 License & Attribution

These projects are created for learning purposes. Feel free to:
- ✅ Use for educational purposes
- ✅ Modify and enhance
- ✅ Share with others
- ✅ Use as portfolio projects

---

## 🤝 Support

### Getting Help
1. Check project README files
2. Read code comments
3. Review error messages
4. Check troubleshooting section
5. Consult API documentation

### Questions?
- Review the SETUP_GUIDE.md
- Check individual project README files
- Read function docstrings
- Examine code comments

---

## ✅ Completion Checklist

### Slab 1
- [ ] Install all Slab 1 dependencies
- [ ] Run data analysis project
- [ ] Run regression project
- [ ] Run matrix operations project
- [ ] Understand all three projects
- [ ] Generate visualizations
- [ ] Review outputs

### Slab 2
- [ ] Install all Slab 2 dependencies
- [ ] Obtain all API keys
- [ ] Configure environment variables
- [ ] Run voice assistant
- [ ] Run sentiment analysis web app
- [ ] Run Gemini integration
- [ ] Run speech to image
- [ ] Test all features
- [ ] Review outputs

---

## 🎉 Congratulations!

After completing both slabs, you will have:
- ✅ Strong Python fundamentals
- ✅ Data analysis & visualization skills
- ✅ Machine learning understanding
- ✅ Web development experience
- ✅ API integration knowledge
- ✅ NLP/AI concepts mastery
- ✅ Real-world project portfolio

**Ready to tackle advanced projects and real-world applications!**

---

**Last Updated:** November 2024  
**Version:** 1.0  
**Status:** ✅ All Projects Complete

