import streamlit as st
import streamlit.components.v1 as components
from analytics_engine import load_analytics, get_overall_stats, get_daily_stats
from gmail_fetcher import get_stored_accounts
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

# Page config
st.set_page_config(
    page_title="Analytics - ThinkSpam",
    page_icon="📊",
    layout="wide"
)

# OpenAI-inspired CSS
st.markdown("""
<style>
    .stApp { background-color: #0D0D0D; }
    
    .analytics-header {
        text-align: center;
        padding: 2rem 0;
        border-bottom: 1px solid rgba(16, 163, 127, 0.2);
        margin-bottom: 2rem;
    }
    
    .analytics-title {
        font-size: 2.5rem;
        font-weight: 700;
        color: #ECECEC;
        margin-bottom: 0.5rem;
    }
    
    .analytics-subtitle {
        color: #8E8E8E;
        font-size: 1.1rem;
    }
    
    .stat-card {
        background: #1A1A1A;
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid rgba(16, 163, 127, 0.2);
        text-align: center;
        transition: all 0.3s;
    }
    
    .stat-card:hover {
        border-color: #10A37F;
        transform: translateY(-3px);
        box-shadow: 0 10px 25px rgba(16, 163, 127, 0.2);
    }
    
    .stat-value {
        font-size: 3rem;
        font-weight: 800;
        color: #10A37F;
        margin-bottom: 0.5rem;
    }
    
    .stat-label {
        font-size: 1.1rem;
        color: #8E8E8E;
        font-weight: 500;
    }
    
    .account-card {
        background: #1A1A1A;
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid rgba(16, 163, 127, 0.2);
        margin-bottom: 1rem;
    }
    
    .account-email {
        color: #10A37F;
        font-weight: 600;
        font-size: 1.1rem;
        margin-bottom: 1rem;
    }
    
    .stat-row {
        display: flex;
        justify-content: space-between;
        padding: 0.5rem 0;
        border-bottom: 1px solid rgba(142, 142, 142, 0.1);
    }
    
    .stat-row-label {
        color: #8E8E8E;
    }
    
    .stat-row-value {
        color: #ECECEC;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Cursor glow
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
        <h3 style='color: #10A37F; margin-bottom: 1rem;'>📊 Analytics System</h3>
        <table style='width: 100%; color: #ECECEC;'>
            <tr><td style='color: #8E8E8E;'>Storage</td><td style='color: #10A37F; text-align: right;'>Local JSON</td></tr>
            <tr><td style='color: #8E8E8E;'>Privacy</td><td style='color: #10A37F; text-align: right;'>100% Offline</td></tr>
            <tr><td style='color: #8E8E8E;'>Retention</td><td style='color: #10A37F; text-align: right;'>Last 1000 scans</td></tr>
        </table>
    </div>
    """, unsafe_allow_html=True)

# Header
st.markdown("""
<div class='analytics-header'>
    <div class='analytics-title'>📊 Analytics Dashboard</div>
    <div class='analytics-subtitle'>Track spam and phishing threats across all your accounts</div>
</div>
""", unsafe_allow_html=True)

# Load analytics
data = load_analytics()
overall = get_overall_stats()

# Overall Statistics Cards
st.markdown("### 📈 Overall Statistics")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class='stat-card'>
        <div class='stat-value'>{overall['total_analyzed']}</div>
        <div class='stat-label'>Total Analyzed</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class='stat-card'>
        <div class='stat-value' style='color: #10A37F;'>{overall['safe']}</div>
        <div class='stat-label'>Safe Emails</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class='stat-card'>
        <div class='stat-value' style='color: #FF9F40;'>{overall['spam']}</div>
        <div class='stat-label'>Spam Detected</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class='stat-card'>
        <div class='stat-value' style='color: #FF6347;'>{overall['phishing']}</div>
        <div class='stat-label'>Phishing Blocked</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Threat Distribution Pie Chart
if overall['total_analyzed'] > 0:
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🥧 Threat Distribution")
        
        fig = go.Figure(data=[go.Pie(
            labels=['Safe', 'Spam', 'Phishing'],
            values=[overall['safe'], overall['spam'], overall['phishing']],
            hole=0.4,
            marker=dict(colors=['#10A37F', '#FF9F40', '#FF6347']),
            textfont=dict(size=16, color='#ECECEC')
        )])
        
        fig.update_layout(
            paper_bgcolor='#0D0D0D',
            plot_bgcolor='#1A1A1A',
            font=dict(color='#ECECEC', size=14),
            showlegend=True,
            legend=dict(
                bgcolor='#1A1A1A',
                bordercolor='rgba(16, 163, 127, 0.2)',
                borderwidth=1
            ),
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 📊 Detection Breakdown")
        
        total = overall['total_analyzed']
        safe_pct = (overall['safe'] / total * 100) if total > 0 else 0
        spam_pct = (overall['spam'] / total * 100) if total > 0 else 0
        phishing_pct = (overall['phishing'] / total * 100) if total > 0 else 0
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=['Safe', 'Spam', 'Phishing'],
            y=[overall['safe'], overall['spam'], overall['phishing']],
            marker=dict(color=['#10A37F', '#FF9F40', '#FF6347']),
            text=[f"{overall['safe']}<br>({safe_pct:.1f}%)", 
                  f"{overall['spam']}<br>({spam_pct:.1f}%)", 
                  f"{overall['phishing']}<br>({phishing_pct:.1f}%)"],
            textposition='auto',
            textfont=dict(size=14, color='#ECECEC')
        ))
        
        fig.update_layout(
            paper_bgcolor='#0D0D0D',
            plot_bgcolor='#1A1A1A',
            font=dict(color='#ECECEC', size=14),
            xaxis=dict(gridcolor='rgba(142, 142, 142, 0.1)'),
            yaxis=dict(gridcolor='rgba(142, 142, 142, 0.1)'),
            height=400,
            showlegend=False
        )
        
        st.plotly_chart(fig, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# Per-Account Statistics
st.markdown("### 👤 Per-Account Statistics")

if data.get('by_account'):
    for account, stats in data['by_account'].items():
        st.markdown(f"""
        <div class='account-card'>
            <div class='account-email'>📧 {account}</div>
            <div class='stat-row'>
                <span class='stat-row-label'>Total Analyzed</span>
                <span class='stat-row-value'>{stats['total']}</span>
            </div>
            <div class='stat-row'>
                <span class='stat-row-label'>✅ Safe</span>
                <span class='stat-row-value' style='color: #10A37F;'>{stats.get('safe', 0)}</span>
            </div>
            <div class='stat-row'>
                <span class='stat-row-label'>⚠️ Spam</span>
                <span class='stat-row-value' style='color: #FF9F40;'>{stats.get('spam', 0)}</span>
            </div>
            <div class='stat-row' style='border-bottom: none;'>
                <span class='stat-row-label'>🚫 Phishing</span>
                <span class='stat-row-value' style='color: #FF6347;'>{stats.get('phishing', 0)}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
else:
    st.info("📭 No analytics data yet. Start analyzing emails from the Email Detector page!")

st.markdown("<br>", unsafe_allow_html=True)

# Export Options
st.markdown("### 💾 Export Data")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📥 Download CSV", use_container_width=True):
        # Create CSV data
        csv_data = []
        for account, stats in data.get('by_account', {}).items():
            csv_data.append({
                'Account': account,
                'Total': stats['total'],
                'Safe': stats.get('safe', 0),
                'Spam': stats.get('spam', 0),
                'Phishing': stats.get('phishing', 0)
            })
        
        if csv_data:
            df = pd.DataFrame(csv_data)
            csv = df.to_csv(index=False)
            st.download_button(
                "Download Analytics.csv",
                csv,
                "thinkspam_analytics.csv",
                "text/csv",
                key='download-csv'
            )
        else:
            st.warning("No data to export")

with col2:
    if st.button("📊 Download JSON", use_container_width=True):
        import json
        json_str = json.dumps(data, indent=2)
        st.download_button(
            "Download Analytics.json",
            json_str,
            "thinkspam_analytics.json",
            "application/json",
            key='download-json'
        )

with col3:
    if st.button("🗑️ Reset Analytics", use_container_width=True, type="secondary"):
        if st.session_state.get('confirm_reset'):
            from analytics_engine import reset_analytics
            reset_analytics()
            st.success("✅ Analytics reset successfully")
            st.rerun()
        else:
            st.session_state.confirm_reset = True
            st.warning("⚠️ Click again to confirm reset")
