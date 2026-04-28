import streamlit as st
import streamlit.components.v1 as components

# Page config
st.set_page_config(
    page_title="ThinkSpam - Offline AI Email Security",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS with OpenAI-inspired theme
st.markdown("""
<style>
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Global styles */
    .stApp {
        background-color: #0D0D0D;
    }
    
    /* Hero section */
    .hero-container {
        text-align: center;
        padding: 4rem 2rem;
        min-height: 80vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
    }
    
    .hero-title {
        font-size: 5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #10A37F 0%, #1A9F7A 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
        animation: fadeInUp 1s ease-out;
    }
    
    .hero-subtitle {
        font-size: 1.5rem;
        color: #8E8E8E;
        max-width: 700px;
        margin: 0 auto 3rem;
        animation: fadeInUp 1.2s ease-out;
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Animated icons */
    .icon-grid {
        display: flex;
        gap: 3rem;
        justify-content: center;
        margin-bottom: 3rem;
    }
    
    .icon-box {
        width: 120px;
        height: 120px;
        background: #1A1A1A;
        border: 2px solid rgba(16, 163, 127, 0.3);
        border-radius: 20px;
        display: flex;
        align-items: center;
        justify-content: center;
        transition: all 0.3s;
        cursor: pointer;
    }
    
    .icon-box:hover {
        border-color: #10A37F;
        transform: translateY(-10px) scale(1.05);
        box-shadow: 0 20px 40px rgba(16, 163, 127, 0.3);
    }
    
    .brain-pulse {
        animation: pulse 2s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.08); }
    }
    
    /* Feature cards */
    .feature-card {
        background: #1A1A1A;
        padding: 2rem;
        border-radius: 12px;
        border: 1px solid rgba(16, 163, 127, 0.2);
        transition: all 0.3s;
        height: 100%;
    }
    
    .feature-card:hover {
        border-color: #10A37F;
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(16, 163, 127, 0.2);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    .feature-title {
        font-size: 1.5rem;
        font-weight: 600;
        color: #ECECEC;
        margin-bottom: 0.5rem;
    }
    
    .feature-desc {
        color: #8E8E8E;
        line-height: 1.6;
    }
    
    /* Buttons */
    .stButton > button {
        background: #FF2344 !important;
        color: #FFF009 !important;
        border: none !important;
        padding: 1rem 2.5rem !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        transition: all 0.3s !important;
    }
    
    .stButton > button:hover {
        background: #FFFFF0 !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 10px 30px rgba(16, 163, 127, 0.4) !important;
    }
    
    /* Page Link Buttons */
    .stLinkButton > a,
    .stPageLink > a,
    [data-testid="stPageLink"] a {
        background: linear-gradient(135deg, #10A37F 0%, #1DB584 100%) !important;
        color: #FFFFFF !important;
        border: 2px solid #10A37F !important;
        padding: 1rem 2rem !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        transition: all 0.3s !important;
        display: inline-block !important;
        text-decoration: none !important;
        cursor: pointer !important;
        box-sizing: border-box !important;
    }
    
    .stLinkButton > a:hover,
    .stPageLink > a:hover,
    [data-testid="stPageLink"] a:hover {
        background: linear-gradient(135deg, #00D9A3 0%, #10A37F 100%) !important;
        border-color: #00D9A3 !important;
        transform: translateY(-3px) !important;
        box-shadow: 0 15px 35px rgba(16, 163, 127, 0.5) !important;
        text-decoration: none !important;
    }
    
    /* Info modal */
    .info-modal {
        background: #1A1A1A;
        padding: 2rem;
        border-radius: 12px;
        border: 2px solid #10A37F;
        margin-bottom: 2rem;
    }
    
    .info-table {
        width: 100%;
        color: #ECECEC;
        border-collapse: collapse;
    }
    
    .info-table td {
        padding: 0.75rem;
        border-bottom: 1px solid rgba(142, 142, 142, 0.1);
    }
    
    .info-label {
        color: #8E8E8E;
    }
    
    .info-value {
        color: #10A37F;
        font-weight: 600;
        text-align: right;
    }
</style>
""", unsafe_allow_html=True)

# Custom cursor glow effect
components.html("""
<div id="cursor-glow" style="position: fixed; width: 300px; height: 300px; 
     border-radius: 50%; background: radial-gradient(circle, rgba(16, 163, 127, 0.15) 0%, transparent 70%); 
     pointer-events: none; transform: translate(-50%, -50%); transition: all 0.1s ease; z-index: 9999;"></div>
<script>
    document.addEventListener('mousemove', (e) => {
        const glow = document.getElementById('cursor-glow');
        glow.style.left = e.clientX + 'px';
        glow.style.top = e.clientY + 'px';
    });
</script>
""", height=0)

# Info icon in top right
col1, col2 = st.columns([6, 1])
with col2:
    if st.button("ℹ️", help="System Information"):
        st.session_state.show_info = not st.session_state.get('show_info', False)

# Info modal
if st.session_state.get('show_info', False):
    st.markdown("""
    <div class='info-modal'>
        <h3 style='color: #10A37F; margin-bottom: 1.5rem;'>🧠 System Information</h3>
        <table class='info-table'>
            <tr>
                <td class='info-label'>LLM Model</td>
                <td class='info-value'>Phi-3 Mini</td>
            </tr>
            <tr>
                <td class='info-label'>Model Size</td>
                <td class='info-value'>450MB</td>
            </tr>
            <tr>
                <td class='info-label'>Accuracy</td>
                <td class='info-value'>93%</td>
            </tr>
            <tr>
                <td class='info-label'>Privacy</td>
                <td class='info-value'>100% Offline</td>
            </tr>
            <tr>
                <td class='info-label'>Speed</td>
                <td class='info-value'>20 emails/sec</td>
            </tr>
            <tr>
                <td class='info-label'>Version</td>
                <td class='info-value'>ThinkSpam v1.0</td>
            </tr>
        </table>
    </div>
    """, unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div class='hero-container'>
    <h1 class='hero-title'>ThinkSpam</h1>
    <p class='hero-subtitle'>
        Offline AI-powered email security with 100% privacy. 
        Detect spam and phishing instantly using local LLM technology.
    </p>
</div>
""", unsafe_allow_html=True)

# Animated Icons
st.markdown("""
<div class='icon-grid'>
    <div class='icon-box brain-pulse'>
        <svg width="70" height="70" viewBox="0 0 24 24" fill="none" stroke="#10A37F" stroke-width="2">
            <path d="M12 5a3 3 0 1 0-5.997.125 4 4 0 0 0-2.526 5.77 4 4 0 0 0 .556 6.588A4 4 0 1 0 12 18Z"/>
            <path d="M12 5a3 3 0 1 1 5.997.125 4 4 0 0 1 2.526 5.77 4 4 0 0 1-.556 6.588A4 4 0 1 1 12 18Z"/>
            <path d="M15 13a4.5 4.5 0 0 1-3-4 4.5 4.5 0 0 1-3 4"/>
        </svg>
    </div>
    <div class='icon-box'>
        <svg width="70" height="70" viewBox="0 0 24 24" fill="none" stroke="#10A37F" stroke-width="2">
            <rect width="20" height="16" x="2" y="4" rx="2"/>
            <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>
        </svg>
    </div>
</div>
""", unsafe_allow_html=True)

# CTA Buttons
st.markdown("<br>", unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    col_a, col_b = st.columns(2)
    with col_a:
        st.page_link("pages/pages-1_Email_Detector.py", label="🔍 Start Detecting", use_container_width=True)
    with col_b:
        st.page_link("pages/pages-2_Analytics.py", label="📊 View Analytics", use_container_width=True)

# Features Section
st.markdown("<br><br><h2 style='text-align: center; color: #ECECEC; font-size: 2.5rem; margin: 3rem 0;'>Why ThinkSpam?</h2>", unsafe_allow_html=True)

features = [
    {"icon": "🔒", "title": "100% Private", "desc": "All email analysis happens locally on your device. No data ever leaves your computer."},
    {"icon": "⚡", "title": "Lightning Fast", "desc": "Analyze 20 emails per second with the lightweight Phi-3 Mini model. Instant verdicts without cloud delays."},
    {"icon": "🎯", "title": "93% Accurate", "desc": "Advanced LLM technology catches phishing, spam, and malicious content that traditional filters miss."},
    {"icon": "📧", "title": "Multi-Account", "desc": "Connect unlimited Gmail accounts and monitor all your inboxes from one unified dashboard."},
    {"icon": "📊", "title": "Smart Analytics", "desc": "Track threats across all accounts with beautiful visualizations and exportable reports."},
    {"icon": "💻", "title": "Laptop Friendly", "desc": "Uses only 450MB disk space and under 2GB RAM. Perfect for students and professionals."}
]

cols = st.columns(3)
for idx, feature in enumerate(features):
    with cols[idx % 3]:
        st.markdown(f"""
        <div class='feature-card'>
            <div class='feature-icon'>{feature['icon']}</div>
            <div class='feature-title'>{feature['title']}</div>
            <div class='feature-desc'>{feature['desc']}</div>
        </div>
        """, unsafe_allow_html=True)