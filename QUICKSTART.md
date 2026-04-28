# 🚀 Quick Setup Commands

Copy and paste these commands for instant setup!

---

## Windows Setup

```powershell
# 1. Create project directory
mkdir thinkspam
cd thinkspam

# 2. Save all provided files to this directory

# 3. Install Ollama
# Download from: https://ollama.com/download
# Or via winget:
winget install Ollama.Ollama

# 4. Pull AI model
ollama pull phi3:mini

# 5. Setup Python environment
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 6. Get Gmail credentials (follow SETUP.md)
# Download credentials.json to project root

# 7. Launch app
start.bat
# Or manually:
streamlit run app.py
```

---

## Linux/Mac Setup

```bash
# 1. Create project directory
mkdir thinkspam
cd thinkspam

# 2. Save all provided files to this directory

# 3. Install Ollama (Mac)
brew install ollama

# 3. Install Ollama (Linux)
curl -fsSL https://ollama.com/install.sh | sh

# 4. Start Ollama server
ollama serve &

# 5. Pull AI model
ollama pull phi3:mini

# 6. Setup Python environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 7. Get Gmail credentials (follow SETUP.md)
# Download credentials.json to project root

# 8. Make launch script executable
chmod +x start.sh

# 9. Launch app
./start.sh
# Or manually:
streamlit run app.py
```

---

## One-Line Install (After downloading files)

**Windows:**
```powershell
python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt && start.bat
```

**Linux/Mac:**
```bash
python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && chmod +x start.sh && ./start.sh
```

---

## Verify Installation

```bash
# Check Python
python --version  # Should be 3.10+

# Check Ollama
ollama list  # Should show phi3:mini

# Check dependencies
pip list  # Should show streamlit, ollama, google-api-python-client

# Test Gmail connection (after credentials.json)
python -c "from gmail_fetcher import authenticate_gmail; print('✓ Gmail API ready')"

# Test Ollama connection
python -c "from detector import check_ollama_connection; print('✓ Ollama ready' if check_ollama_connection() else '✗ Ollama not running')"
```

---

## First Run Checklist

- [ ] Python 3.10+ installed
- [ ] Ollama installed and running (`ollama serve`)
- [ ] phi3:mini model downloaded (`ollama pull phi3:mini`)
- [ ] Virtual environment created and activated
- [ ] Python packages installed (`pip install -r requirements.txt`)
- [ ] `credentials.json` in project root
- [ ] Gmail API enabled in Google Cloud Console
- [ ] OAuth consent screen configured
- [ ] Test user (yourself) added

---

## Common First-Run Commands

```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Start Ollama (if not running)
ollama serve

# List available models
ollama list

# Test model
ollama run phi3:mini "Is this spam: Click here to win $1000"

# Clear Streamlit cache
streamlit cache clear

# Run on different port
streamlit run app.py --server.port 8502

# Disable browser auto-open
streamlit run app.py --server.headless true
```

---

## Post-Setup Tasks

### 1. Authenticate First Gmail Account
```bash
streamlit run app.py
# Browser opens → Navigate to Email Detector page → Click "+ Add New Account"
```

### 2. Scan First Batch
```bash
# In Email Detector page:
# Select account → Click "Scan Emails" → Click "Analyze" on any email
```

### 3. View Analytics
```bash
# Navigate to Analytics page → See statistics
```

---

## Troubleshooting Quick Fixes

```bash
# Ollama connection refused
ollama serve  # In separate terminal

# Module not found
pip install -r requirements.txt

# Streamlit not found
pip install streamlit

# Port already in use
streamlit run app.py --server.port 8502

# credentials.json not found
# Download from Google Cloud Console and place in project root

# Clear all data and restart
rm -rf data/
rm -rf venv/
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

## Update Commands

```bash
# Update Python packages
pip install --upgrade -r requirements.txt

# Update Ollama
# Windows: winget upgrade Ollama.Ollama
# Mac: brew upgrade ollama
# Linux: curl -fsSL https://ollama.com/install.sh | sh

# Update Ollama model
ollama pull phi3:mini

# Update Streamlit
pip install --upgrade streamlit
```

---

## Development Mode

```bash
# Run with auto-reload
streamlit run app.py --server.runOnSave true

# Show full error traces
streamlit run app.py --logger.level=debug

# Disable theming
streamlit run app.py --theme.base="dark"
```

---

**Ready to go! 🎉**

If everything is checked off, run:
```bash
streamlit run app.py
```

Browser opens at `http://localhost:8501`
