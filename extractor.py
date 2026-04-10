import re
import urllib.parse
from datetime import datetime
import whois
import tldextract

def extract_features(url):
    """
    Extracts features from a URL to predict if it's phishing or benign.
    Returns a dictionary of features.
    """
    if not url.startswith('http://') and not url.startswith('https://'):
        url = 'http://' + url

    parsed_url = urllib.parse.urlparse(url)
    domain = parsed_url.netloc

    features = {}

    # Lexical features
    features['url_length'] = len(url)
    features['domain_length'] = len(domain)
    features['has_ip'] = 1 if re.search(r'\d+\.\d+\.\d+\.\d+', domain) else 0
    features['has_at_symbol'] = 1 if '@' in url else 0
    features['has_https'] = 1 if parsed_url.scheme == 'https' else 0
    features['count_dots'] = url.count('.')
    features['count_hyphens'] = url.count('-')
    features['count_subdomains'] = domain.count('.')
    features['has_redirects'] = 1 if '//' in parsed_url.path else 0
    features['path_length'] = len(parsed_url.path)
    
    # WHOIS features (Domain age)
    try:
        extracted = tldextract.extract(url)
        root_domain = f"{extracted.domain}.{extracted.suffix}"
        if root_domain == ".": # Could not extract root domain
            root_domain = domain

        domain_info = whois.whois(root_domain)
        
        creation_date = domain_info.creation_date
        if type(creation_date) is list:
            creation_date = creation_date[0]
            
        if creation_date:
            age = (datetime.now() - creation_date).days
            features['domain_age_days'] = age
        else:
            features['domain_age_days'] = -1  # Indicates missing or unknown age
            
    except Exception as e:
        features['domain_age_days'] = -1  # Default if whois fails

    return features
