# Gmail API Setup Guide

This guide walks you through setting up Gmail API credentials for ThinkSpam.

---

## 📋 Prerequisites

- Google account
- 10 minutes of time
- Internet connection (one-time setup)

---

## 🚀 Step-by-Step Setup

### Step 1: Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click **"Select a project"** → **"New Project"**
3. Enter project name: **ThinkSpam**
4. Click **"Create"**
5. Wait for project creation (30 seconds)

### Step 2: Enable Gmail API

1. In search bar, type **"Gmail API"**
2. Click on **"Gmail API"** result
3. Click **"Enable"** button
4. Wait for activation (~1 minute)

### Step 3: Configure OAuth Consent Screen

1. Go to **"APIs & Services"** → **"OAuth consent screen"**
2. Select **"External"** (unless using Workspace)
3. Click **"Create"**

**Fill in required fields:**
- **App name:** ThinkSpam
- **User support email:** Your email
- **Developer contact:** Your email

4. Click **"Save and Continue"**
5. **Data Access** Click **"Add or Remove Scopes"**
   - Search for: `gmail.readonly`
   - Check the box for `https://www.googleapis.com/auth/gmail.readonly`
   - Click **"Update"** → **"Save and Continue"**

6. **Test users page:** 
   - Click **"Add Users"**
   - Add your Gmail addresses (one per line)
   - Click **"Add"** → **"Save and Continue"**

7. Review summary and click **"Back to Dashboard"**

### Step 4: Create OAuth Credentials

1. Go to **"APIs & Services"** → **"Credentials"**
2. Click **"+ Create Credentials"** → **"OAuth client ID"**
3. **Application type:** Desktop app
4. **Name:** ThinkSpam Desktop Client
5. Click **"Create"**

### Step 5: Download Credentials

1. You'll see a popup with Client ID and Secret
2. Click **"Download JSON"**
3. Save file as **`credentials.json`**
4. Move this file to your ThinkSpam project root directory

**Final file location:**
```
thinkspam/
├── credentials.json  ← HERE
├── app.py
├── requirements.txt
└── ...
```

---

## ✅ Verify Setup

Run this test command:
```bash
python -c "from gmail_fetcher import authenticate_gmail; authenticate_gmail()"
```

**Expected behavior:**
1. Browser opens automatically
2. Select your Google account
3. Warning: "Google hasn't verified this app" → Click **"Advanced"** → **"Go to ThinkSpam (unsafe)"**
4. Check **"Select all"** permissions
5. Click **"Continue"**
6. Success message: "The authentication flow has completed"
7. Token saved to `data/tokens/token.json`

---

## 🔒 Security Notes

### What ThinkSpam Can Access
- ✅ **Read-only** access to your Gmail
- ✅ Cannot send, delete, or modify emails
- ✅ Token stored locally, never uploaded

### Token Management
- **Location:** `data/tokens/`
- **Expiry:** Never (unless revoked)
- **Multi-account:** Each account gets separate token file

### Revoking Access
1. Visit [Google Account Permissions](https://myaccount.google.com/permissions)
2. Find "ThinkSpam"
3. Click **"Remove Access"**
4. Delete local token file

---

## 🐛 Troubleshooting

### Error: "credentials.json not found"
**Fix:** Ensure file is in project root, not in subdirectory

### Error: "Access blocked: This app's request is invalid"
**Fix:** Make sure you added yourself as a test user in OAuth consent screen

### Error: "redirect_uri_mismatch"
**Fix:** Recreate credentials with "Desktop app" type (not "Web application")

### Browser doesn't open
**Fix:** Copy URL from terminal and paste in browser manually

### "Gmail API has not been used in project"
**Fix:** Wait 5 minutes after enabling API, then try again

---

## 🔄 Adding Multiple Accounts

After first account setup:

1. In ThinkSpam app, click **"+ Add New Account"**
2. Authenticate with different Google account
3. Token saved as `token_accountname_gmail_com.json`

---

## 📊 Quota Limits

**Free tier limits:**
- 1 billion API queries/day
- 250 queries/second/user

**ThinkSpam usage:**
- ~20 queries per scan (20 emails)
- ~1000 scans before hitting limits (extremely generous)

---

## 💡 Tips

1. **Use test account first** to familiarize yourself
2. **Backup tokens** if reinstalling OS
3. **Revoke and recreate** if token compromised
4. **One project** can serve unlimited accounts

---

## 📤 Sharing Without Credentials (For Developers)

If you're sharing this project without your credentials:

### Users Will See This Structure
```
credentials.json.example  ← Template to copy
credentials.json          ← NOT INCLUDED (you create this)
data/tokens/             ← NOT INCLUDED (auto-generated)
```

### Recipients Should Follow These Steps

1. **Copy the template:**
   ```bash
   cp credentials.json.example credentials.json
   ```

2. **Get their own credentials:**
   - Follow **Steps 1-5** above to create their own Google API credentials
   - Download their `credentials.json` from Google Cloud Console
   - Replace the local `credentials.json` with theirs

3. **Run the app:**
   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

---

## 🆘 Still Need Help?

- [Google OAuth Documentation](https://developers.google.com/identity/protocols/oauth2)
- [Gmail API Python Quickstart](https://developers.google.com/gmail/api/quickstart/python)
- [ThinkSpam Issues](https://github.com/yourusername/thinkspam/issues)

---

**Setup Complete! 🎉**

Return to main README and run:
```bash
streamlit run app.py
```
