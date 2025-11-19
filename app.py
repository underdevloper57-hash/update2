import os
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import stock_engine

app = Flask(__name__)
CORS(app)

# --- PAGE ROUTES ---
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/learn')
def learn():
    return render_template('learn.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/signup')
def signup():
    return render_template('signup.html')

# --- API ROUTES ---

# API: Analyze Stock (Used by Dashboard)
@app.route('/api/analyze', methods=['POST'])
def analyze():
    try:
        data = request.json
        ticker = data.get('ticker', 'TCS')
        
        # Call the AI Engine
        result = stock_engine.analyze_ticker(ticker)
        
        if result:
            return jsonify(result)
        else:
            return jsonify({"error": "Ticker not found. Try adding .NS (e.g. INFY.NS)"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# API: Market Status (Used by Home Page AI Section)
@app.route('/api/market_status', methods=['GET'])
def market_status():
    try:
        # Automatically fetches NIFTY 50 data
        result = stock_engine.analyze_ticker('^NSEI')
        if result:
            result['ticker'] = "NIFTY 50" # Rename for display
            return jsonify(result)
        return jsonify({"error": "Market data unavailable"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# API: Chatbot (Used by Floating Widget)
@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        user_msg = request.json.get('message', '')
        response = stock_engine.get_chat_response(user_msg)
        return jsonify({"response": response})
    except Exception as e:
        return jsonify({"response": "I'm having trouble connecting right now."})

if __name__ == '__main__':
    print("\n--- AlphaFlow Server Started ---")
    print("👉 Go to: http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
