"""
Sentiment Analysis Web Application - HTML Template
"""

html_template = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sentiment Analysis App</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        .header {
            text-align: center;
            color: white;
            margin-bottom: 40px;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }
        
        .header p {
            font-size: 1.1em;
            opacity: 0.9;
        }
        
        .main-content {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 30px;
        }
        
        @media (max-width: 768px) {
            .main-content {
                grid-template-columns: 1fr;
            }
        }
        
        .card {
            background: white;
            border-radius: 10px;
            padding: 25px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            transition: transform 0.3s, box-shadow 0.3s;
        }
        
        .card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0,0,0,0.3);
        }
        
        .card h2 {
            color: #667eea;
            margin-bottom: 20px;
            font-size: 1.5em;
        }
        
        .form-group {
            margin-bottom: 15px;
        }
        
        label {
            display: block;
            margin-bottom: 8px;
            color: #333;
            font-weight: 500;
        }
        
        textarea {
            width: 100%;
            min-height: 150px;
            padding: 12px;
            border: 2px solid #e0e0e0;
            border-radius: 5px;
            font-family: inherit;
            resize: vertical;
            transition: border-color 0.3s;
        }
        
        textarea:focus {
            outline: none;
            border-color: #667eea;
        }
        
        button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 5px;
            font-size: 1em;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
            font-weight: 600;
        }
        
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        
        button:active {
            transform: translateY(0);
        }
        
        .button-group {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }
        
        .secondary-btn {
            background: #95a5a6;
        }
        
        .secondary-btn:hover {
            background: #7f8c8d;
            box-shadow: 0 5px 15px rgba(149, 165, 166, 0.4);
        }
        
        .danger-btn {
            background: #e74c3c;
        }
        
        .danger-btn:hover {
            background: #c0392b;
            box-shadow: 0 5px 15px rgba(231, 76, 60, 0.4);
        }
        
        .result-box {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            padding: 20px;
            border-radius: 8px;
            margin-top: 20px;
            border-left: 5px solid #667eea;
        }
        
        .result-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }
        
        .sentiment-badge {
            font-size: 2em;
            padding: 5px 15px;
            border-radius: 20px;
            font-weight: bold;
        }
        
        .positive {
            background: #d4edda;
            color: #155724;
        }
        
        .negative {
            background: #f8d7da;
            color: #721c24;
        }
        
        .neutral {
            background: #fff3cd;
            color: #856404;
        }
        
        .score-display {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
            margin-top: 15px;
        }
        
        .score-item {
            background: white;
            padding: 15px;
            border-radius: 5px;
            text-align: center;
        }
        
        .score-label {
            color: #666;
            font-size: 0.9em;
            margin-bottom: 8px;
            font-weight: 500;
        }
        
        .score-value {
            font-size: 1.8em;
            color: #667eea;
            font-weight: bold;
        }
        
        .progress-bar {
            width: 100%;
            height: 8px;
            background: #e0e0e0;
            border-radius: 4px;
            overflow: hidden;
            margin-top: 8px;
        }
        
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            transition: width 0.3s;
        }
        
        .history-item {
            background: #f9f9f9;
            padding: 12px;
            margin-bottom: 10px;
            border-radius: 5px;
            border-left: 4px solid #667eea;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .history-text {
            flex: 1;
            color: #333;
        }
        
        .history-sentiment {
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.85em;
            font-weight: 600;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin-top: 20px;
        }
        
        .stat-box {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }
        
        .stat-value {
            font-size: 2em;
            font-weight: bold;
            margin-bottom: 5px;
        }
        
        .stat-label {
            font-size: 0.9em;
            opacity: 0.9;
        }
        
        .message {
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 15px;
            display: none;
        }
        
        .message.show {
            display: block;
        }
        
        .message.error {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
        
        .message.success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        
        .loading {
            display: none;
            text-align: center;
            color: #667eea;
        }
        
        .loading.show {
            display: block;
        }
        
        .spinner {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 30px;
            height: 30px;
            animation: spin 1s linear infinite;
            margin: 10px auto;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .visualization-container {
            margin-top: 20px;
            text-align: center;
        }
        
        .visualization-container img {
            max-width: 100%;
            border-radius: 8px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        
        .tab-buttons {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }
        
        .tab-btn {
            padding: 10px 20px;
            background: white;
            border: 2px solid #667eea;
            color: #667eea;
            border-radius: 5px;
            cursor: pointer;
            transition: all 0.3s;
            font-weight: 600;
        }
        
        .tab-btn.active {
            background: #667eea;
            color: white;
        }
        
        .tab-content {
            display: none;
        }
        
        .tab-content.active {
            display: block;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎯 Sentiment Analysis Tool</h1>
            <p>Analyze text sentiment using advanced NLP</p>
        </div>
        
        <div class="main-content">
            <!-- Input Section -->
            <div class="card">
                <h2>📝 Analyze Text</h2>
                <div id="message" class="message"></div>
                <div id="loading" class="loading">
                    <div class="spinner"></div>
                    <p>Analyzing...</p>
                </div>
                
                <form id="analysisForm" onsubmit="analyzeText(event)">
                    <div class="form-group">
                        <label for="textInput">Enter Text to Analyze:</label>
                        <textarea id="textInput" placeholder="Type or paste your text here..." required></textarea>
                    </div>
                    <button type="submit">Analyze Sentiment</button>
                </form>
                
                <div id="result" class="result-box" style="display: none;">
                    <div class="result-header">
                        <div>
                            <h3 style="color: #333; margin-bottom: 10px;">Results:</h3>
                            <p id="analyzedText" style="color: #666; font-size: 0.9em;"></p>
                        </div>
                        <div id="sentimentEmoji" style="font-size: 3em;"></div>
                    </div>
                    
                    <div style="background: white; padding: 15px; border-radius: 8px; margin: 15px 0;">
                        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px;">
                            <span id="sentimentLabel" style="font-weight: bold; color: #667eea;"></span>
                        </div>
                        <div class="score-display">
                            <div class="score-item">
                                <div class="score-label">Polarity</div>
                                <div class="score-value" id="polarity">0.00</div>
                                <div style="color: #999; font-size: 0.8em;">(-1 to 1)</div>
                            </div>
                            <div class="score-item">
                                <div class="score-label">Subjectivity</div>
                                <div class="score-value" id="subjectivity">0.00</div>
                                <div style="color: #999; font-size: 0.8em;">(0 to 1)</div>
                            </div>
                        </div>
                    </div>
                    
                    <div style="background: white; padding: 15px; border-radius: 8px;">
                        <p style="color: #666; font-size: 0.9em; margin-bottom: 8px;">Interpretation:</p>
                        <div style="background: #f5f5f5; padding: 10px; border-radius: 5px;">
                            <p id="interpretation" style="color: #333;"></p>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- History Section -->
            <div class="card">
                <h2>📊 Recent Analysis</h2>
                <div class="tab-buttons">
                    <button class="tab-btn active" onclick="switchTab('history')">History</button>
                    <button class="tab-btn" onclick="switchTab('stats')">Statistics</button>
                </div>
                
                <div id="history" class="tab-content active">
                    <div id="historyList" style="max-height: 400px; overflow-y: auto;">
                        <p style="color: #999; text-align: center;">No analyses yet</p>
                    </div>
                </div>
                
                <div id="stats" class="tab-content">
                    <div id="statsContainer">
                        <p style="color: #999; text-align: center;">Perform analyses to see statistics</p>
                    </div>
                </div>
                
                <div class="button-group" style="margin-top: 20px;">
                    <button onclick="loadHistory()" class="secondary-btn">Refresh</button>
                    <button onclick="downloadStats()" class="secondary-btn">Export</button>
                    <button onclick="clearHistory()" class="danger-btn">Clear All</button>
                </div>
            </div>
        </div>
        
        <!-- Visualization Section -->
        <div class="card">
            <h2>📈 Visualizations</h2>
            <div id="visualizationContainer" class="visualization-container">
                <p style="color: #999; text-align: center;">Perform analyses to see visualizations</p>
            </div>
            <div style="text-align: center; margin-top: 15px;">
                <button onclick="loadVisualization()" class="secondary-btn">Generate Chart</button>
            </div>
        </div>
    </div>
    
    <script>
        function showMessage(message, type) {
            const msgDiv = document.getElementById('message');
            msgDiv.textContent = message;
            msgDiv.className = `message show ${type}`;
            setTimeout(() => {
                msgDiv.classList.remove('show');
            }, 5000);
        }
        
        function showLoading(show) {
            const loading = document.getElementById('loading');
            if (show) {
                loading.classList.add('show');
            } else {
                loading.classList.remove('show');
            }
        }
        
        async function analyzeText(event) {
            event.preventDefault();
            const text = document.getElementById('textInput').value.trim();
            
            if (!text) {
                showMessage('Please enter some text', 'error');
                return;
            }
            
            showLoading(true);
            
            try {
                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ text: text })
                });
                
                const data = await response.json();
                
                if (!response.ok) {
                    showMessage(data.error || 'Analysis failed', 'error');
                    showLoading(false);
                    return;
                }
                
                displayResult(data);
                loadHistory();
                showMessage('Analysis complete!', 'success');
            } catch (error) {
                showMessage('Error: ' + error.message, 'error');
            } finally {
                showLoading(false);
            }
        }
        
        function displayResult(data) {
            const resultDiv = document.getElementById('result');
            const polarity = data.polarity;
            const subjectivity = data.subjectivity;
            
            document.getElementById('analyzedText').textContent = '"' + (data.text.substring(0, 100) + (data.text.length > 100 ? '...' : '')) + '"';
            document.getElementById('sentimentEmoji').textContent = data.emoji;
            document.getElementById('sentimentLabel').textContent = data.sentiment;
            document.getElementById('polarity').textContent = data.polarity.toFixed(4);
            document.getElementById('subjectivity').textContent = data.subjectivity.toFixed(4);
            
            // Update sentiment badge color
            const badgeDiv = document.querySelector('.sentiment-badge');
            if (data.sentiment === 'Positive') {
                resultDiv.style.borderLeftColor = '#27ae60';
            } else if (data.sentiment === 'Negative') {
                resultDiv.style.borderLeftColor = '#e74c3c';
            } else {
                resultDiv.style.borderLeftColor = '#f39c12';
            }
            
            // Interpretation
            let interpretation = '';
            if (polarity > 0.7) {
                interpretation = 'Very positive sentiment with strong emotional expression.';
            } else if (polarity > 0.3) {
                interpretation = 'Positive sentiment. The text expresses favorable views.';
            } else if (polarity > -0.3) {
                interpretation = 'Neutral sentiment. The text is relatively objective.';
            } else if (polarity > -0.7) {
                interpretation = 'Negative sentiment. The text expresses unfavorable views.';
            } else {
                interpretation = 'Very negative sentiment with strong negative emotion.';
            }
            
            interpretation += ' ';
            
            if (subjectivity > 0.7) {
                interpretation += 'Highly subjective with personal opinions.';
            } else if (subjectivity > 0.4) {
                interpretation += 'Moderately subjective with some personal opinion.';
            } else {
                interpretation += 'Relatively objective and factual.';
            }
            
            document.getElementById('interpretation').textContent = interpretation;
            resultDiv.style.display = 'block';
        }
        
        async function loadHistory() {
            try {
                const response = await fetch('/history');
                const history = await response.json();
                
                if (history.length === 0) {
                    document.getElementById('historyList').innerHTML = '<p style="color: #999; text-align: center;">No analyses yet</p>';
                    return;
                }
                
                let historyHTML = '';
                history.slice().reverse().forEach((item, index) => {
                    let badgeClass = item.sentiment.toLowerCase();
                    historyHTML += `
                        <div class="history-item">
                            <div class="history-text">
                                <p><strong>${item.text.substring(0, 50)}${item.text.length > 50 ? '...' : ''}</strong></p>
                                <p style="font-size: 0.8em; color: #999;">Polarity: ${item.polarity}</p>
                            </div>
                            <div class="history-sentiment ${badgeClass}">${item.sentiment}</div>
                        </div>
                    `;
                });
                
                document.getElementById('historyList').innerHTML = historyHTML;
            } catch (error) {
                console.error('Error loading history:', error);
            }
        }
        
        async function loadStats() {
            try {
                const response = await fetch('/stats');
                const stats = await response.json();
                
                if (response.ok) {
                    const statsHTML = `
                        <div class="stats-grid">
                            <div class="stat-box">
                                <div class="stat-value">${stats.total_analyses}</div>
                                <div class="stat-label">Total Analyses</div>
                            </div>
                            <div class="stat-box" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
                                <div class="stat-value">${stats.avg_polarity.toFixed(3)}</div>
                                <div class="stat-label">Avg Polarity</div>
                            </div>
                            <div class="stat-box" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
                                <div class="stat-value">${(stats.avg_subjectivity * 100).toFixed(0)}%</div>
                                <div class="stat-label">Avg Subjectivity</div>
                            </div>
                            <div class="stat-box" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
                                <div class="stat-value">${stats.positive_count}</div>
                                <div class="stat-label">Positive</div>
                            </div>
                            <div class="stat-box" style="background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);">
                                <div class="stat-value">${stats.negative_count}</div>
                                <div class="stat-label">Negative</div>
                            </div>
                            <div class="stat-box" style="background: linear-gradient(135deg, #30cfd0 0%, #330867 100%);">
                                <div class="stat-value">${stats.neutral_count}</div>
                                <div class="stat-label">Neutral</div>
                            </div>
                        </div>
                    `;
                    document.getElementById('statsContainer').innerHTML = statsHTML;
                } else {
                    document.getElementById('statsContainer').innerHTML = '<p style="color: #999; text-align: center;">No data available</p>';
                }
            } catch (error) {
                console.error('Error loading stats:', error);
            }
        }
        
        async function loadVisualization() {
            try {
                const response = await fetch('/visualization');
                const data = await response.json();
                
                if (response.ok) {
                    document.getElementById('visualizationContainer').innerHTML = `<img src="data:image/png;base64,${data.plot}" alt="Visualization">`;
                } else {
                    showMessage(data.error || 'Visualization failed', 'error');
                }
            } catch (error) {
                showMessage('Error: ' + error.message, 'error');
            }
        }
        
        async function clearHistory() {
            if (confirm('Are you sure you want to clear all analysis history?')) {
                try {
                    await fetch('/clear-history', { method: 'POST' });
                    document.getElementById('historyList').innerHTML = '<p style="color: #999; text-align: center;">No analyses yet</p>';
                    document.getElementById('result').style.display = 'none';
                    document.getElementById('statsContainer').innerHTML = '<p style="color: #999; text-align: center;">Perform analyses to see statistics</p>';
                    document.getElementById('visualizationContainer').innerHTML = '<p style="color: #999; text-align: center;">Perform analyses to see visualizations</p>';
                    showMessage('History cleared', 'success');
                } catch (error) {
                    showMessage('Error: ' + error.message, 'error');
                }
            }
        }
        
        function downloadStats() {
            window.location.href = '/export';
        }
        
        function switchTab(tab) {
            // Hide all tabs
            document.getElementById('history').classList.remove('active');
            document.getElementById('stats').classList.remove('active');
            
            // Remove active from all buttons
            document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
            
            // Show selected tab
            document.getElementById(tab).classList.add('active');
            
            // Add active to clicked button
            event.target.classList.add('active');
            
            if (tab === 'stats') {
                loadStats();
            }
        }
        
        // Load history on page load
        window.addEventListener('DOMContentLoaded', () => {
            loadHistory();
        });
    </script>
</body>
</html>
'''

# This should be saved as templates/index.html
print(html_template)
