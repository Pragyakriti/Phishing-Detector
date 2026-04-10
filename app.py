from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd
import os
from extractor import extract_features

app = Flask(__name__)

# Load model and feature list globally
MODEL_PATH = 'models/phishing_model.pkl'
model_data = None
model = None
feature_names = None

# We'll load the model inside the request or gracefully handle if it doesn't exist
def load_model():
    global model_data, model, feature_names
    if os.path.exists(MODEL_PATH):
        model_data = joblib.load(MODEL_PATH)
        model = model_data['model']
        feature_names = model_data['features']
        return True
    return False

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        url = request.form.get('url')
        if not url:
            return render_template('index.html', error="Please enter a valid URL.")
            
        if not load_model():
            return render_template('index.html', error="Model not found. Please train the model first.", url=url)
            
        try:
            # 1. Extract Features
            features_dict = extract_features(url)
            
            # 2. Format into DataFrame matching training data
            df_features = pd.DataFrame([features_dict])
            # Ensure columns match the model
            df_features = df_features[feature_names]
            
            # 3. Predict
            prediction = model.predict(df_features)[0]
            probability = model.predict_proba(df_features)[0][1] # prob of class 1 (phishing)
            
            risk_score = round(probability * 100, 2)
            
            is_phishing = bool(prediction == 1)
            
            return render_template('index.html', 
                                   url=url, 
                                   is_phishing=is_phishing, 
                                   risk_score=risk_score,
                                   features=features_dict)
                                   
        except Exception as e:
            return render_template('index.html', error=f"An error occurred: {str(e)}", url=url)
            
    return render_template('index.html')

@app.route('/api/check', methods=['POST'])
def check_api():
    """API endpoint for browser extensions or external tools"""
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({'error': 'Missing URL parameter'}), 400
        
    url = data['url']
    if not load_model():
        return jsonify({'error': 'Model not loaded'}), 500
        
    try:
        features_dict = extract_features(url)
        df_features = pd.DataFrame([features_dict])[feature_names]
        prediction = model.predict(df_features)[0]
        probability = model.predict_proba(df_features)[0][1]
        
        return jsonify({
            'url': url,
            'is_phishing': bool(prediction == 1),
            'risk_score': round(probability * 100, 2),
            'features': features_dict
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
