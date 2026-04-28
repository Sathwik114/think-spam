# 📂 Project Directory Structure

After setup, your ThinkSpam directory should look like this:

```
thinkspam/
│
├── 📄 app.py                          # Main homepage (Hero, Features)
│
├── 📁 pages/                          # Streamlit multi-page structure
│   ├── 1_🔍_Email_Detector.py        # Email scanning & analysis page
│   └── 2_📊_Analytics.py              # Analytics dashboard page
│
├── 📄 gmail_fetcher.py                # Gmail API integration
├── 📄 detector.py                     # Ollama LLM spam detection
├── 📄 analytics_engine.py             # Statistics tracking engine
│
├── 📄 requirements.txt                # Python dependencies
├── 📄 README.md                       # Main documentation
├── 📄 SETUP.md                        # Gmail API setup guide
├── 📄 .gitignore                      # Git ignore rules
│
├── 📄 start.bat                       # Windows quick-start script
├── 📄 start.sh                        # Linux/Mac quick-start script
│
├── 🔐 credentials.json                # Gmail OAuth credentials (YOU CREATE)
│
├── 📁 data/                           # Auto-generated data directory
│   ├── 📁 tokens/                     # OAuth tokens (one per account)
│   │   ├── token_account1_gmail_com.json
│   │   ├── token_account2_gmail_com.json
│   │   └── ...
│   │
│   └── 📄 analytics.json              # Statistics database
│
└── 📁 venv/                           # Python virtual environment
    └── ... (auto-generated)
```

---

## 📋 File Descriptions

### Core Application Files

| File | Purpose | You Edit? |
|------|---------|-----------|
| `app.py` | Homepage with hero section, features, navigation | Optional |
| `pages/1_🔍_Email_Detector.py` | Email scanning interface | Optional |
| `pages/2_📊_Analytics.py` | Analytics dashboard | Optional |

### Backend Modules

| File | Purpose | You Edit? |
|------|---------|-----------|
| `gmail_fetcher.py` | Gmail API authentication & email retrieval | No |
| `detector.py` | LLM prompt engineering & spam analysis | Optional |
| `analytics_engine.py` | Statistics storage & retrieval | No |

### Configuration Files

| File | Purpose | You Edit? |
|------|---------|-----------|
| `requirements.txt` | Python package dependencies | Rarely |
| `credentials.json` | Gmail OAuth credentials | Never (auto-download) |
| `.gitignore` | Files to exclude from git | Rarely |

### Documentation

| File | Purpose |
|------|---------|
| `README.md` | Quick start guide, features, troubleshooting |
| `SETUP.md` | Detailed Gmail API setup walkthrough |
| `DIRECTORY.md` | This file - project structure |

### Scripts

| File | Purpose | Platform |
|------|---------|----------|
| `start.bat` | One-click launcher | Windows |
| `start.sh` | One-click launcher | Linux/Mac |

### Auto-Generated Directories

| Directory | Contents | Backup? |
|-----------|----------|---------|
| `data/tokens/` | OAuth tokens (one per Gmail account) | Yes (if reformatting) |
| `data/analytics.json` | Statistics history | Optional |
| `venv/` | Python virtual environment | No (rebuild with `python -m venv venv`) |

---

## 🔧 Customization Guide

### Change Detection Model

Edit `detector.py`:
```python
# Line 20
def detect_spam(email_data, model="phi3:mini"):
    # Change to: phi3:medium, llama3.2, etc.
```

### Adjust Email Scan Limit

Edit `pages/1_🔍_Email_Detector.py`:
```python
# Line 160
max_emails = st.slider("Emails to Scan", 5, 100, 20)
#                                          ^   ^   ^
#                                        min max default
```

### Modify Detection Prompt

Edit `detector.py`:
```python
# Lines 4-18
PROMPT_TEMPLATE = """You are an email security expert..."""
# Customize instructions, add examples, change format
```

### Change Theme Colors

Edit CSS in any `.py` file:
```css
/* Primary color: #10A37F (teal) */
/* Dark background: #0D0D0D */
/* Surface: #1A1A1A */
/* Text: #ECECEC */
```

### Add New Page

1. Create `pages/3_⚙️_Settings.py`
2. Copy structure from existing page
3. Streamlit auto-detects and adds to sidebar

---

## 📦 Size Reference

| Item | Size |
|------|------|
| Python files | ~30 KB |
| Dependencies (installed) | ~150 MB |
| Ollama phi3:mini model | 450 MB |
| Virtual environment | ~100 MB |
| **Total project** | **~700 MB** |

---

## 🗂️ File Organization Tips

1. **Keep `credentials.json` safe** - This is your Gmail API key
2. **Backup `data/tokens/`** - Contains authenticated sessions
3. **Export analytics regularly** - `data/analytics.json` grows over time
4. **Don't commit tokens to git** - Already in `.gitignore`
5. **One project, many accounts** - No need for multiple installations

---

## 🔄 Clean Reinstall

Remove everything except:
- Your modified files (if any)
- `credentials.json`
- `data/tokens/` (to keep accounts)
- `data/analytics.json` (to keep history)

Then:
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

---

## 📚 Related Documentation

- [README.md](README.md) - Quick start & features
- [SETUP.md](SETUP.md) - Gmail API configuration
- [Streamlit Docs](https://docs.streamlit.io)
- [Ollama Docs](https://ollama.com/docs)


| Model Command                                | Why Better Than Phi-3                                | Speed       | Acc (Spam Tasks) | Size  |
| -------------------------------------------- | ---------------------------------------------------- | ----------- | ---------------- | ----- |
| ollama pull llama3.1:8b-instruct-q4_K_M      | Top overall—stronger reasoning, fewer hallucinations | 18-28 tok/s | 92%+             | 4.7GB |
| ollama pull mistral-nemo:12b-instruct-q4_K_M | Fastest high-quality                                 | 30+ tok/s   | 90%              | 7GB   |
| ollama pull qwen2.5:7b-instruct-q4_K_M       | Excellent classification                             | 25 tok/s    | 91%              | 4.5GB |
| ollama pull gemma2:9b-instruct-q4_K_M        | Structured JSON output                               | 20 tok/s    | 90%              | 5.5GB |