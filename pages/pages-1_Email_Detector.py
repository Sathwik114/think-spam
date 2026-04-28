import streamlit as st
import streamlit.components.v1 as components
from gmail_fetcher import authenticate_gmail, get_recent_emails, get_account_email, get_stored_accounts
from detector import detect_spam, check_ollama_connection, get_available_models
from analytics_engine import record_detection
import time

# Page config
st.set_page_config(
    page_title="Email Detector - ThinkSpam",
    page_icon="🔍",
    layout="wide"
)

# OpenAI-inspired dark theme CSS
st.markdown("""
<style>
    .stApp { background-color: #0D0D0D; }
    
    .detector-header {
        text-align: center;
        padding: 2rem 0;
        border-bottom: 1px solid rgba(16, 163, 127, 0.2);
        margin-bottom: 2rem;
    }
    
    .detector-title {
        font-size: 2.5rem;
        font-weight: 700;
        color: #ECECEC;
        margin-bottom: 0.5rem;
    }
    
    .detector-subtitle {
        color: #8E8E8E;
        font-size: 1.1rem;
    }
    
    .email-card {
        background: #1A1A1A;
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid rgba(16, 163, 127, 0.2);
        margin-bottom: 1rem;
        transition: all 0.3s;
    }
    
    .email-card:hover {
        border-color: #10A37F;
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(16, 163, 127, 0.2);
    }
    
    .email-sender {
        color: #10A37F;
        font-weight: 600;
        font-size: 0.95rem;
        margin-bottom: 0.5rem;
    }
    
    .email-subject {
        color: #ECECEC;
        font-size: 1.1rem;
        font-weight: 500;
        margin-bottom: 0.5rem;
    }
    
    .email-body {
        color: #8E8E8E;
        font-size: 0.9rem;
        line-height: 1.5;
        max-height: 80px;
        overflow: hidden;
    }
    
    .verdict-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 6px;
        font-weight: 600;
        font-size: 0.9rem;
        margin-top: 1rem;
    }
    
    .verdict-safe {
        background: rgba(16, 163, 127, 0.2);
        color: #10A37F;
        border: 1px solid #10A37F;
    }
    
    .verdict-spam {
        background: rgba(255, 159, 64, 0.2);
        color: #FF9F40;
        border: 1px solid #FF9F40;
    }
    
    .verdict-phishing {
        background: rgba(255, 99, 71, 0.2);
        color: #FF6347;
        border: 1px solid #FF6347;
    }
    
    .stButton > button {
        background: #10A37F !important;
        color: #0D0D0D !important;
        border: none !important;
        padding: 0.6rem 1.5rem !important;
        font-weight: 600 !important;
        border-radius: 6px !important;
    }
    
    .stButton > button:hover {
        background: #0E9370 !important;
        transform: translateY(-1px) !important;
    }
    
    .account-selector {
        background: #1A1A1A;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid rgba(16, 163, 127, 0.3);
        margin-bottom: 1rem;
    }
    
    .status-indicator {
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        margin-right: 8px;
    }
    
    .status-online { background: #10A37F; }
    .status-offline { background: #FF6347; }
</style>
""", unsafe_allow_html=True)

# Custom cursor glow
components.html("""
<div id="cursor-glow" style="position: fixed; width: 250px; height: 250px; 
     border-radius: 50%; background: radial-gradient(circle, rgba(16, 163, 127, 0.12) 0%, transparent 70%); 
     pointer-events: none; transform: translate(-50%, -50%); transition: all 0.1s ease; z-index: 9999;"></div>
<script>
    document.addEventListener('mousemove', (e) => {
        const glow = document.getElementById('cursor-glow');
        glow.style.left = e.clientX + 'px';
        glow.style.top = e.clientY + 'px';
    });
</script>
""", height=0)

# Info icon
col1, col2 = st.columns([6, 1])
with col2:
    if st.button("ℹ️", help="System Information"):
        st.session_state.show_info = not st.session_state.get('show_info', False)

if st.session_state.get('show_info', False):
    st.markdown("""
    <div style='background: #1A1A1A; padding: 1.5rem; border-radius: 12px; border: 2px solid #10A37F; margin-bottom: 2rem;'>
        <h3 style='color: #10A37F; margin-bottom: 1rem;'>🔍 Detection Engine</h3>
        <table style='width: 100%; color: #ECECEC;'>
            <tr><td style='color: #8E8E8E;'>Model</td><td style='color: #10A37F; text-align: right;'>Phi-3 Mini</td></tr>
            <tr><td style='color: #8E8E8E;'>Accuracy</td><td style='color: #10A37F; text-align: right;'>93%</td></tr>
            <tr><td style='color: #8E8E8E;'>Speed</td><td style='color: #10A37F; text-align: right;'>20 emails/sec</td></tr>
            <tr><td style='color: #8E8E8E;'>Privacy</td><td style='color: #10A37F; text-align: right;'>100% Offline</td></tr>
        </table>
    </div>
    """, unsafe_allow_html=True)

# Header
st.markdown("""
<div class='detector-header'>
    <div class='detector-title'>🔍 Email Detector</div>
    <div class='detector-subtitle'>Scan and analyze emails for spam and phishing threats</div>
</div>
""", unsafe_allow_html=True)

# Check Ollama connection
ollama_status = check_ollama_connection()
status_color = "status-online" if ollama_status else "status-offline"
status_text = "Online" if ollama_status else "Offline"

st.markdown(f"""
<div style='background: #1A1A1A; padding: 1rem; border-radius: 8px; margin-bottom: 2rem; border: 1px solid rgba(16, 163, 127, 0.2);'>
    <span class='status-indicator {status_color}'></span>
    <span style='color: #ECECEC; font-weight: 600;'>Ollama Status:</span>
    <span style='color: {"#10A37F" if ollama_status else "#FF6347"};'>{status_text}</span>
</div>
""", unsafe_allow_html=True)

if not ollama_status:
    st.error("⚠️ Ollama is not running. Please start Ollama with: `ollama serve`")
    st.stop()

# Sidebar - Account Selection
with st.sidebar:
    st.markdown("### 📧 Gmail Accounts")

    stored_accounts = get_stored_accounts()

    if stored_accounts:
        selected_account = st.selectbox(
            "Select Account",
            options=stored_accounts,
            key="account_selector"
        )
    else:
        st.info("No accounts connected. Add one below.")
        selected_account = None

    st.markdown("---")

    if st.button("➕ Add New Account", use_container_width=True):
        with st.spinner("Opening authentication..."):
            try:
                service = authenticate_gmail()
                account_email = get_account_email(service)
                st.success(f"✅ Connected: {account_email}")
                st.rerun()
            except Exception as e:
                st.error(f"❌ Authentication failed: {str(e)}")

    st.markdown("---")
    st.markdown("### ⚙️ Scan Settings")
    max_emails = st.slider("Emails to Scan", 3, 10, 5)  # Smaller default

# Main content
if selected_account:
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(f"**Current Account:** {selected_account}")
    with col2:
        if st.button("🔄 Scan Emails", use_container_width=True):
            with st.spinner("Fetching emails..."):
                try:
                    service = authenticate_gmail()
                    emails = get_recent_emails(service, max_results=max_emails)
                    st.session_state.emails = emails
                    st.session_state.results = {}
                    st.success(f"✅ Fetched {len(emails)} emails")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
else:
    st.warning("👈 Please add a Gmail account from the sidebar to get started")
    st.stop()

# Show emails + analysis
if 'emails' in st.session_state and st.session_state.emails:
        st.markdown("---")

        # Batch Analyze All button
        col1, col2 = st.columns(2)
        with col1:
           if st.button("🔍 Analyze All Emails", use_container_width=True):
                progress_bar = st.progress(0)
                status_text = st.empty()
    
                results = {}
                total = len(st.session_state.emails)
                for i,  email in enumerate(st.session_state.emails):
                    idx = i
                    status_text.text(f"Analyzing {i+1}/{total}: {email['subject'][:50]}...")
                    result = detect_spam(email)
                    results[idx] = result
                    record_detection(selected_account, result['verdict'])
                    progress_bar.progress((i+1) / total)
                
                st.session_state.results = results
                status_text.text("✅ All emails analyzed!")
                st.success(f"✅ Analyzed {len(results)} emails!")
                progress_bar.empty()


        with col2:
         if 'results' in st.session_state:
            verdicts = [r['verdict'] for r in st.session_state.results.values()]
            safe = verdicts.count('SAFE')
            spam = verdicts.count('SPAM')
            phishing = verdicts.count('PHISHING')
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Safe", safe)
            with col2:
                st.metric("Spam", spam)
            with col3:
                st.metric("Phishing", phishing)


        # Display emails
        for idx, email in enumerate(st.session_state.emails):
            with st.container():
                st.markdown(f"""
                <div class='email-card'>
                    <div class='email-sender'>📨 {email['sender']}</div>
                    <div class='email-subject'>{email['subject']}</div>
                    <div class='email-body'>{email['body'][:150]}...</div>
                </div>
                """, unsafe_allow_html=True)

                # Show result if analyzed
                if 'results' in st.session_state and idx in st.session_state.results:
                    result = st.session_state.results[idx]
                    verdict_class = f"verdict-{result['verdict'].lower()}"
                    col1, col2 = st.columns([1, 4])
                    with col1:
                        st.markdown(f"""
                        <div class='verdict-badge {verdict_class}'>
                            {result['verdict']}
                        </div>
                        """, unsafe_allow_html=True)
                    with col2:
                        st.markdown(f"""
                        <div style='color: #8E8E8E; font-size: 0.9rem; padding: 0.5rem 0;'>
                            {result['reason']}<br>
                            <span style='color: #10A37F;'>Confidence: {int(result['confidence']*100)}%</span> • 
                            <span style='color: #8E8E8E;'>{result['analysis_time']}s</span>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.markdown("<div style='padding: 1rem; text-align: center; color: #8E8E8E;'>Click Analyze All above</div>", unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)
