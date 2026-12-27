"""
app.py  —  LGU Campus Navigation System
Run with:  streamlit run app.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st

# ── page config (must be first Streamlit call) ────────────────────────
st.set_page_config(
    page_title="LGU Campus Navigator",
    page_icon="🗺",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── global CSS ────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root {
    --lgu-green: #16834A;
    --lgu-dark: #0B5132;
    --lgu-deep: #073B26;
    --lgu-pale: #EAF6EF;
    --lgu-border: #D8E9DE;
    --lgu-text: #183329;
    --lgu-muted: #668074;
}
html, body, [class*="css"], [data-testid="stAppViewContainer"] {
    font-family: 'Inter', 'Segoe UI', sans-serif;
}
.stApp { background: #F7FAF8; color: var(--lgu-text); }
[data-testid="stHeader"] { background: rgba(247,250,248,.92); }
.block-container { padding-top: 1.7rem; padding-bottom: 2.5rem; max-width: 1440px; }

/* LGU green sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0B5132 0%, #073B26 100%);
    border-right: 1px solid rgba(255,255,255,.10);
}
[data-testid="stSidebar"] * { color: #F5FFF8 !important; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #D7F0E0 !important; }
[data-testid="stSidebar"] .stRadio > div {
    background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.10);
    border-radius: 14px; padding: 7px; gap: 5px;
}
[data-testid="stSidebar"] .stRadio label {
    padding: 9px 10px; border-radius: 9px; font-weight: 600;
}
[data-testid="stSidebar"] .stRadio label:hover { background: rgba(255,255,255,.12); }
[data-testid="stSidebar"] hr { border-color: rgba(255,255,255,.18); }

/* Main headings and typography */
h1, h2, h3 { color: #123D29 !important; letter-spacing: -.025em; }
p, label, .stMarkdown { color: var(--lgu-text); }
[data-testid="stCaptionContainer"] { color: var(--lgu-muted); }

/* Dashboard hero */
.lgu-hero {
    background: linear-gradient(115deg, #0B5132 0%, #16834A 62%, #2A9B60 100%);
    border-radius: 20px; padding: 25px 30px; margin: 0 0 24px 0;
    box-shadow: 0 12px 28px rgba(11,81,50,.14); color: white;
    display: flex; justify-content: space-between; align-items: center; gap: 18px;
}
.lgu-hero h1 { color: white !important; font-size: 1.75rem; margin: 0 0 6px 0; font-weight: 800; }
.lgu-hero p { color: #E2F5E9 !important; margin: 0; font-size: .94rem; }
.lgu-kicker { color: #C5EBD2; font-size: .72rem; font-weight: 800; letter-spacing: .13em; text-transform: uppercase; margin-bottom: 8px; }
.lgu-pill { white-space: nowrap; border: 1px solid rgba(255,255,255,.35); background: rgba(255,255,255,.12); border-radius: 999px; padding: 9px 14px; font-size: .78rem; font-weight: 700; }

/* Metrics */
[data-testid="stMetric"] {
    background: #FFFFFF; border: 1px solid var(--lgu-border); border-radius: 15px;
    padding: 16px 18px; box-shadow: 0 4px 14px rgba(14,68,42,.045);
}
[data-testid="stMetricLabel"] { color: #668074 !important; font-size: .82rem !important; font-weight: 650 !important; }
[data-testid="stMetricValue"] { color: #0B5132 !important; font-weight: 800 !important; }
[data-testid="stMetricDelta"] { font-weight: 600; }

/* Buttons */
.stButton > button, .stDownloadButton > button {
    background: linear-gradient(135deg, #16834A, #0B6840); color: #FFFFFF;
    border: 1px solid #16834A; border-radius: 10px; min-height: 2.65rem;
    padding: .55rem 1.15rem; font-weight: 700; transition: all .18s ease;
    box-shadow: 0 4px 10px rgba(22,131,74,.13);
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background: #0B5132; border-color: #0B5132; color: #FFFFFF;
    transform: translateY(-1px); box-shadow: 0 7px 15px rgba(11,81,50,.18);
}
.stButton > button:focus, .stDownloadButton > button:focus { box-shadow: 0 0 0 .2rem rgba(22,131,74,.18); }

/* Inputs */
.stTextInput input, .stNumberInput input, .stTextArea textarea,
.stSelectbox [data-baseweb="select"] > div, .stMultiSelect [data-baseweb="select"] > div {
    border-radius: 10px !important; border-color: #C9DFD1 !important; background: #FFFFFF;
}
[data-baseweb="select"] [data-testid="stMarkdownContainer"] p { color: #183329 !important; }
.stCheckbox label, .stRadio label { font-weight: 550; }

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #EAF6EF; border: 1px solid #D8E9DE; border-radius: 12px;
    padding: 5px; gap: 5px;
}
.stTabs [data-baseweb="tab"] { border-radius: 9px; color: #286044; font-weight: 650; }
.stTabs [aria-selected="true"] { background: #16834A !important; color: white !important; }
.stTabs [data-baseweb="tab-highlight"] { background: transparent; }

/* Data, charts and expanders */
[data-testid="stDataFrame"], [data-testid="stTable"] { border: 1px solid var(--lgu-border); border-radius: 12px; overflow: hidden; }
details { background: #FFFFFF; border: 1px solid var(--lgu-border); border-radius: 12px; }
hr { border: none; border-top: 1px solid #DCEAE1; margin: 1.15rem 0; }
[data-testid="stAlert"] { border-radius: 12px; }
[data-testid="stPlotlyChart"] { background: #FFFFFF; border: 1px solid var(--lgu-border); border-radius: 15px; padding: 7px; }
footer { visibility: hidden; }
@media (max-width: 700px) {
    .lgu-hero { padding: 20px; border-radius: 15px; }
    .lgu-hero h1 { font-size: 1.35rem; }
    .lgu-pill { display: none; }
}
</style>
""", unsafe_allow_html=True)

# ── init session state ────────────────────────────────────────────────
from streamlit_utils import init_state
init_state()

# ── sidebar navigation ────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 8px 0 16px 0;'>
        <div style='font-size:2.4rem;'>🗺</div>
        <div style='font-size:1.1rem; font-weight:800; color:white; letter-spacing:0.5px;'>
            LGU Campus Navigator
        </div>
        <div style='font-size:0.72rem; color:#90CAF9; margin-top:3px;'>
            COE 363 · Group 13 · DSA Project
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio(
        "Navigation",
        options=[
            "🗺  Find Path",
            "📊  Compare Algorithms",
            "📚  Learn Algorithms",
            "⚙️  Manage Graph",
            "📈  Dataset EDA",
        ],
        label_visibility="collapsed",
    )

    st.markdown("---")

    g = st.session_state.graph
    stats = g.stats()
    st.markdown(f"""
    <div style='background:rgba(255,255,255,0.1); border-radius:10px; padding:12px 14px;'>
        <div style='color:#90CAF9; font-size:0.72rem; font-weight:700; letter-spacing:1px;
                    text-transform:uppercase; margin-bottom:8px;'>Campus Stats</div>
        <div style='display:flex; justify-content:space-between; margin-bottom:4px;'>
            <span style='color:white; font-size:0.88rem;'>📍 Locations</span>
            <span style='color:#FFD600; font-weight:800;'>{stats['nodes']}</span>
        </div>
        <div style='display:flex; justify-content:space-between;'>
            <span style='color:white; font-size:0.88rem;'>🔗 Paths</span>
            <span style='color:#FFD600; font-weight:800;'>{stats['edges']}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── main dashboard identity banner ────────────────────────────────────
st.markdown("""
<div class="lgu-hero">
  <div>
    <div class="lgu-kicker">Lahore Garrison University · AI Python Project</div>
    <h1>Intelligent Campus Management &amp; Navigation</h1>
    <p>Explore campus facilities, discover routes and compare intelligent search algorithms.</p>
  </div>
  <div class="lgu-pill">● &nbsp; CAMPUS PORTAL</div>
</div>
""", unsafe_allow_html=True)

# ── route to pages ────────────────────────────────────────────────────
if "Find Path" in page:
    from pages_nav.page_navigate import render
    render()
elif "Compare" in page:
    from pages_nav.page_compare import render
    render()
elif "Learn" in page:
    from pages_nav.page_learn import render
    render()
elif "Manage" in page:
    from pages_nav.page_manage import render
    render()

elif "EDA" in page:
    from pages_nav.page_analytics import render
    render()
