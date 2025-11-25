"""
Sentiment Analysis Web Application using Flask
Analyzes user-entered text and classifies it as positive, negative, or neutral
Displays polarity and subjectivity scores
"""

from flask import Flask, render_template, request, jsonify
from textblob import TextBlob
import matplotlib.pyplot as plt
from io import BytesIO
import base64
import re
import os
import secrets

app = Flask(__name__)
# Generate secure secret key from environment or use randomly generated fallback
app.config['SECRET_KEY'] = os.getenv('FLASK_SECRET_KEY', secrets.token_hex(32))

# Store analysis history
analysis_history = []

def analyze_sentiment(text):
    """Analyze sentiment of text using TextBlob"""
    blob = TextBlob(text)
    
    # Get polarity and subjectivity
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    
    # Determine sentiment label
    if polarity > 0.1:
        sentiment = 'Positive'
        emoji = '😊'
    elif polarity < -0.1:
        sentiment = 'Negative'
        emoji = '😞'
    else:
        sentiment = 'Neutral'
        emoji = '😐'
    
    return {
        'text': text,
        'sentiment': sentiment,
        'emoji': emoji,
        'polarity': round(polarity, 4),
        'subjectivity': round(subjectivity, 4),
        'polarity_percent': round(polarity * 100, 2),
        'subjectivity_percent': round(subjectivity * 100, 2)
    }

def get_sentiment_color(polarity):
    """Get color based on polarity"""
    if polarity > 0.1:
        return '#27ae60'  # Green for positive
    elif polarity < -0.1:
        return '#e74c3c'  # Red for negative
    else:
        return '#f39c12'  # Orange for neutral

def create_visualization(analyses):
    """Create visualization of sentiment analysis"""
    if not analyses:
        return None
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Sentiment Analysis Overview', fontsize=16, fontweight='bold')
    
    # 1. Polarity Distribution
    ax1 = axes[0, 0]
    polarities = [a['polarity'] for a in analyses]
    colors = [get_sentiment_color(p) for p in polarities]
    ax1.bar(range(len(polarities)), polarities, color=colors)
    ax1.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    ax1.set_xlabel('Analysis #')
    ax1.set_ylabel('Polarity Score')
    ax1.set_title('Polarity Scores Over Time')
    ax1.set_ylim(-1, 1)
    ax1.grid(True, alpha=0.3)
    
    # 2. Subjectivity Distribution
    ax2 = axes[0, 1]
    subjectivities = [a['subjectivity'] for a in analyses]
    ax2.plot(range(len(subjectivities)), subjectivities, marker='o', color='#3498db', linewidth=2)
    ax2.fill_between(range(len(subjectivities)), subjectivities, alpha=0.3, color='#3498db')
    ax2.set_xlabel('Analysis #')
    ax2.set_ylabel('Subjectivity Score')
    ax2.set_title('Subjectivity Trend')
    ax2.set_ylim(0, 1)
    ax2.grid(True, alpha=0.3)
    
    # 3. Sentiment Distribution (Pie chart)
    ax3 = axes[1, 0]
    sentiments = [a['sentiment'] for a in analyses]
    sentiment_counts = {
        'Positive': sentiments.count('Positive'),
        'Negative': sentiments.count('Negative'),
        'Neutral': sentiments.count('Neutral')
    }
    colors_pie = ['#27ae60', '#e74c3c', '#f39c12']
    ax3.pie(sentiment_counts.values(), labels=sentiment_counts.keys(), autopct='%1.1f%%',
            colors=colors_pie, startangle=90)
    ax3.set_title('Sentiment Distribution')
    
    # 4. Polarity vs Subjectivity Scatter
    ax4 = axes[1, 1]
    ax4.scatter(polarities, subjectivities, s=100, alpha=0.6, color='#9b59b6')
    ax4.set_xlabel('Polarity Score')
    ax4.set_ylabel('Subjectivity Score')
    ax4.set_title('Polarity vs Subjectivity')
    ax4.grid(True, alpha=0.3)
    ax4.set_xlim(-1, 1)
    ax4.set_ylim(0, 1)
    
    plt.tight_layout()
    
    # Convert to base64 for embedding in HTML
    img = BytesIO()
    plt.savefig(img, format='png', bbox_inches='tight', dpi=100)
    img.seek(0)
    plot_url = base64.b64encode(img.getvalue()).decode()
    plt.close()
    
    return plot_url

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """Analyze sentiment"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid JSON data'}), 400
        
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({'error': 'Please enter some text'}), 400
        
        # Security: Limit text length to prevent abuse
        if len(text) > 5000:
            return jsonify({'error': 'Text is too long (max 5000 characters)'}), 400
        
        result = analyze_sentiment(text)
        analysis_history.append(result)
        
        # Keep only last 50 analyses
        if len(analysis_history) > 50:
            analysis_history.pop(0)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': f'Error during analysis: {str(e)}'}), 500
        return jsonify({'error': str(e)}), 500

@app.route('/history')
def get_history():
    """Get analysis history"""
    return jsonify(analysis_history)

@app.route('/clear-history', methods=['POST'])
def clear_history():
    """Clear analysis history"""
    global analysis_history
    analysis_history = []
    return jsonify({'message': 'History cleared'})

@app.route('/visualization')
def visualization():
    """Get visualization"""
    if not analysis_history:
        return jsonify({'error': 'No data to visualize'}), 400
    
    try:
        plot_url = create_visualization(analysis_history)
        return jsonify({'plot': plot_url})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/stats')
def get_stats():
    """Get statistics"""
    if not analysis_history:
        return jsonify({'error': 'No data available'}), 400
    
    polarities = [a['polarity'] for a in analysis_history]
    subjectivities = [a['subjectivity'] for a in analysis_history]
    sentiments = [a['sentiment'] for a in analysis_history]
    
    stats = {
        'total_analyses': len(analysis_history),
        'avg_polarity': round(sum(polarities) / len(polarities), 4),
        'avg_subjectivity': round(sum(subjectivities) / len(subjectivities), 4),
        'max_polarity': round(max(polarities), 4),
        'min_polarity': round(min(polarities), 4),
        'positive_count': sentiments.count('Positive'),
        'negative_count': sentiments.count('Negative'),
        'neutral_count': sentiments.count('Neutral')
    }
    
    return jsonify(stats)

@app.route('/export')
def export_data():
    """Export analysis data"""
    import csv
    from flask import make_response
    
    if not analysis_history:
        return jsonify({'error': 'No data to export'}), 400
    
    output = []
    output.append(['Text', 'Sentiment', 'Polarity', 'Subjectivity'])
    
    for analysis in analysis_history:
        output.append([
            analysis['text'],
            analysis['sentiment'],
            analysis['polarity'],
            analysis['subjectivity']
        ])
    
    # Create CSV response
    response = make_response()
    response.data = '\n'.join([','.join(map(str, row)) for row in output])
    response.headers['Content-Disposition'] = 'attachment; filename=sentiment_analysis.csv'
    response.headers['Content-Type'] = 'text/csv'
    
    return response

if __name__ == '__main__':
    print("╔════════════════════════════════════════════════════════╗")
    print("║   Sentiment Analysis Web Application                   ║")
    print("╚════════════════════════════════════════════════════════╝\n")
    print("⚠ SETUP REQUIRED:")
    print("1. Install required packages:")
    print("   pip install flask textblob matplotlib")
    print()
    print("2. Starting Flask application...")
    print("3. Open http://localhost:5000 in your browser")
    print("="*60 + "\n")
    
    app.run(debug=True, port=5000)
