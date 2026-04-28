import json
import os
from datetime import datetime
from collections import defaultdict

ANALYTICS_FILE = "data/analytics.json"

def init_analytics():
    """Initialize analytics file"""
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(ANALYTICS_FILE):
        save_analytics({
            'total_analyzed': 0,
            'safe': 0,
            'spam': 0,
            'phishing': 0,
            'by_account': {},
            'history': []
        })

def load_analytics():
    """Load analytics from file"""
    init_analytics()
    try:
        with open(ANALYTICS_FILE, 'r') as f:
            return json.load(f)
    except:
        return {
            'total_analyzed': 0,
            'safe': 0,
            'spam': 0,
            'phishing': 0,
            'by_account': {},
            'history': []
        }

def save_analytics(data):
    """Save analytics to file"""
    with open(ANALYTICS_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def record_detection(account_email, verdict):
    """Record a detection result"""
    data = load_analytics()
    
    data['total_analyzed'] += 1
    
    verdict_lower = verdict.lower()
    if verdict_lower == 'safe':
        data['safe'] += 1
    elif verdict_lower == 'spam':
        data['spam'] += 1
    elif verdict_lower == 'phishing':
        data['phishing'] += 1
    
    # Per-account statistics
    if account_email not in data['by_account']:
        data['by_account'][account_email] = {
            'total': 0,
            'safe': 0,
            'spam': 0,
            'phishing': 0
        }
    
    data['by_account'][account_email]['total'] += 1
    if verdict_lower in ['safe', 'spam', 'phishing']:
        data['by_account'][account_email][verdict_lower] += 1
    
    # History
    data['history'].append({
        'timestamp': datetime.now().isoformat(),
        'account': account_email,
        'verdict': verdict
    })
    
    # Keep only last 1000 records
    if len(data['history']) > 1000:
        data['history'] = data['history'][-1000:]
    
    save_analytics(data)
    return data

def get_account_stats(account_email):
    """Get statistics for specific account"""
    data = load_analytics()
    return data['by_account'].get(account_email, {
        'total': 0,
        'safe': 0,
        'spam': 0,
        'phishing': 0
    })

def get_overall_stats():
    """Get overall statistics"""
    data = load_analytics()
    return {
        'total_analyzed': data['total_analyzed'],
        'safe': data['safe'],
        'spam': data['spam'],
        'phishing': data['phishing']
    }

def get_daily_stats(days=7):
    """Get statistics for last N days"""
    data = load_analytics()
    history = data.get('history', [])
    
    daily_counts = defaultdict(lambda: {'safe': 0, 'spam': 0, 'phishing': 0})
    
    for record in history[-days*100:]:  # Approximate last N days
        try:
            date = record['timestamp'].split('T')[0]
            verdict = record['verdict'].lower()
            if verdict in ['safe', 'spam', 'phishing']:
                daily_counts[date][verdict] += 1
        except:
            continue
    
    return dict(daily_counts)

def reset_analytics():
    """Reset all analytics"""
    save_analytics({
        'total_analyzed': 0,
        'safe': 0,
        'spam': 0,
        'phishing': 0,
        'by_account': {},
        'history': []
    })
