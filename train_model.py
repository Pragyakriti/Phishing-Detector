import pandas as pd
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import os

def create_synthetic_dataset():
    """
    Creates a small synthetic dataset to train the model, 
    so the project is functional out of the box.
    """
    np.random.seed(42)
    
    # Generate Benign Data (Class 0)
    n_benign = 500
    benign_data = {
        'url_length': np.random.randint(15, 60, n_benign),
        'domain_length': np.random.randint(5, 20, n_benign),
        'has_ip': np.zeros(n_benign, dtype=int),
        'has_at_symbol': np.zeros(n_benign, dtype=int),
        'has_https': np.ones(n_benign, dtype=int), # mostly https
        'count_dots': np.random.randint(1, 4, n_benign),
        'count_hyphens': np.random.randint(0, 2, n_benign),
        'count_subdomains': np.random.randint(1, 3, n_benign),
        'has_redirects': np.zeros(n_benign, dtype=int),
        'path_length': np.random.randint(0, 30, n_benign),
        'domain_age_days': np.random.randint(365, 365*10, n_benign),
        'label': np.zeros(n_benign, dtype=int)
    }
    
    # Generate Phishing Data (Class 1)
    n_phish = 500
    phish_data = {
        'url_length': np.random.randint(40, 150, n_phish),
        'domain_length': np.random.randint(15, 40, n_phish),
        'has_ip': np.random.binomial(1, 0.3, n_phish), # 30% have IP
        'has_at_symbol': np.random.binomial(1, 0.2, n_phish),
        'has_https': np.random.binomial(1, 0.4, n_phish), # 40% have https
        'count_dots': np.random.randint(2, 6, n_phish),
        'count_hyphens': np.random.randint(1, 5, n_phish),
        'count_subdomains': np.random.randint(2, 5, n_phish),
        'has_redirects': np.random.binomial(1, 0.3, n_phish),
        'path_length': np.random.randint(20, 80, n_phish),
        'domain_age_days': np.random.randint(-1, 365, n_phish), # Newly created or unknown (-1)
        'label': np.ones(n_phish, dtype=int)
    }
    
    df_benign = pd.DataFrame(benign_data)
    df_phish = pd.DataFrame(phish_data)
    
    df = pd.concat([df_benign, df_phish], ignore_index=True)
    return df

def train_and_save_model():
    print("Generating synthetic dataset...")
    df = create_synthetic_dataset()
    
    # Features and labels
    X = df.drop('label', axis=1)
    y = df['label']
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train model
    print("Training Random Forest model...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Model Accuracy: {accuracy * 100:.2f}%")
    print(classification_report(y_test, y_pred))
    
    # Save model and feature names (columns)
    model_data = {
        'model': model,
        'features': list(X.columns)
    }
    
    os.makedirs('models', exist_ok=True)
    joblib.dump(model_data, 'models/phishing_model.pkl')
    print("Model saved to 'models/phishing_model.pkl'")

if __name__ == '__main__':
    train_and_save_model()
