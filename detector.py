import ollama
import time

PROMPT_TEMPLATE = """You are an expert email analyst. Analyze this email for spam/phishing.

Email:
FROM: {sender}
SUBJECT: {subject}
BODY: {body}

Rules for SAFE:
- From legitimate companies (gmail.com, amazon.com, bank domains)
- Normal business emails (receipts, statements, confirmations)
- No urgent demands for money/passwords
- Good grammar and formatting

Rules for SPAM/PHISHING:
- Generic greetings ("Dear User")
- Urgent demands ("Act now or lose account")
- Money requests, password resets
- Suspicious links/shortened URLs
- Poor grammar/spelling
- "You won" / lottery claims

Respond EXACTLY in this format (no extra text):
VERDICT: SAFE|SPAM|PHISHING
CONFIDENCE: 0.0-1.0
REASON: [1 sentence only]

Example SAFE:
FROM: noreply@amazon.com
SUBJECT: Your order confirmation
VERDICT: SAFE
CONFIDENCE: 0.95
REASON: Legitimate Amazon order confirmation email.

Example SPAM:
FROM: lottery@win.com
SUBJECT: You won $1M!
VERDICT: SPAM
CONFIDENCE: 0.98
REASON: Obvious lottery scam with suspicious sender."""


def detect_spam(email_data, model="akritrimai/Llama-SH-GPT:latest"):
    """Analyze email using Ollama LLM"""
    try:
        prompt = PROMPT_TEMPLATE.format(
            sender=email_data.get('sender', 'Unknown'),
            subject=email_data.get('subject', 'No Subject'),
            body=email_data.get('body', '')[:1000]
        )
        
        start_time = time.time()
        
        response = ollama.chat(
            model=model,
            messages=[{'role': 'user', 'content': prompt}]
        )
        
        analysis_time = time.time() - start_time
        
        result = parse_llm_response(response['message']['content'])
        result['analysis_time'] = round(analysis_time, 2)
        return result
        
    except Exception as e:
        return {
            'verdict': 'ERROR',
            'reason': f'Analysis failed: {str(e)}',
            'confidence': 0.0,
            'analysis_time': 0
        }

def parse_llm_response(text):
    """Parse LLM response into structured format"""
    lines = text.strip().split('\n')
    
    verdict = 'UNKNOWN'
    reason = 'No reason provided'
    confidence = 0.5
    
    for line in lines:
        line = line.strip()
        if line.startswith('VERDICT:'):
            verdict = line.split(':', 1)[1].strip().upper()
            if verdict not in ['SAFE', 'SPAM', 'PHISHING']:
                verdict = 'SAFE' if 'safe' in verdict.lower() else 'SPAM'
        elif line.startswith('REASON:'):
            reason = line.split(':', 1)[1].strip()
        elif line.startswith('CONFIDENCE:'):
            try:
                confidence = float(line.split(':', 1)[1].strip())
                confidence = max(0.0, min(1.0, confidence))
            except:
                confidence = 0.7
    
    return {
        'verdict': verdict,
        'reason': reason,
        'confidence': confidence
    }

def check_ollama_connection():
    """Check if Ollama is running"""
    try:
        ollama.list()
        return True
    except:
        return False

def get_available_models():
    """Get list of available Ollama models"""
    try:
        models = ollama.list()
        return [model['name'] for model in models.get('models', [])]
    except:
        return []
