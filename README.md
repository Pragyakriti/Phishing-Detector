# Phishing URL Detector

An AI-powered cybersecurity web application designed to analyze links and determine whether they are safe or malicious (phishing attempts).

## Project Overview

This project bridges together several core systems:
1. **Feature Extraction:** Analyzes lexical characteristics (URL length, IP usage, suspicious symbols) and domain attributes (Domain Age via WHOIS).
2. **Machine Learning Engine:** Utilizes a custom-trained Random Forest Classifier to predict the likelihood of a URL being a phishing attempt, alongside calculating a concrete Risk Score.
3. **Responsive Web UI:** A modern, glassmorphic frontend built with HTML and CSS for secure and accessible link scanning via an intuitive dashboard.
4. **Developer API:** Includes a built-in programmatic API endpoint (`/api/check`) allowing background requests formatted as JSON to receive instant threat insights.

## Setup and Installation

### 1. Clone the repository
```bash
git clone <your-repository-url>
cd phishing-detector
```

### 2. Set up a Virtual Environment
```bash
# Create the virtual environment
python -m venv venv

# Activate it (Windows)
.\venv\Scripts\activate

# Activate it (macOS/Linux)
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Train the Machine Learning Model
Before running the application, you must generate the synthetic dataset and train the Random Forest model.
```bash
python train_model.py
```
*This script will compile features and output the generated weights into the `models/phishing_model.pkl` directory.*

### 5. Run the Application
```bash
python app.py
```
The Flask server will start. You can now access the interface locally at `http://127.0.0.1:5000`.

## API Documentation

You can bypass the frontend and interact with the application programmatically by sending a POST request to `/api/check`.

**Request:**
```http
POST /api/check
Content-Type: application/json

{
  "url": "https://example.com"
}
```

**Response:**
```json
{
  "url": "https://example.com",
  "is_phishing": false,
  "risk_score": 14.5,
  "features": {
    "url_length": 19,
    "domain_age_days": 1054,
    "has_ip": 0,
    "has_https": 1,
    "...": "..."
  }
}
```
