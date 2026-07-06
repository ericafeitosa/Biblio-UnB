CSS = """
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500;600&family=DM+Mono:wght@400;500&display=swap');

:root {
    --bg:          #161616;
    --sidebar:     #1C1C1C;
    --surface:     #232323;
    --surface-alt: #2A2A2A;
    --border:      #3A3A3A;
    --ink:         #F5F3EE;
    --ink-soft:    #C7C2BA;
    --ink-faint:   #8F8A83;
    --accent:      #3D5A80;
    --accent-lt:   #5B7FA6;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--bg);
    color: var(--ink-soft);
}
[data-testid="stAppViewContainer"], [data-testid="stMain"], .main, .stApp {
    background-color: var(--bg) !important;
}
#MainMenu, footer, header
.block-container { padding: 2.5rem 3.5rem 4rem; max-width: 1200px; }

section[data-testid="stSidebar"] {
    background: var(--sidebar) !important;
    border-right: 1px solid #262626;
    width: 220px !important;
}
section[data-testid="stSidebar"] > div { padding: 2rem 1.4rem; }
section[data-testid="stSidebar"] * { color: #D4CFC6 !important; }
section[data-testid="stSidebar"] .stSelectbox label {
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: #8A847E !important;
    font-weight: 600;
    margin-bottom: 0.6rem;
}
section[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: var(--surface-alt) !important;
    border: 1px solid var(--border) !important;
    border-radius: 4px;
}
section[data-testid="stSidebar"] [data-baseweb="select"] span { color: #E8E4DE !important; }

.logo {
    font-family: 'DM Serif Display', serif;
    font-size: 1.35rem;
    color: var(--ink) !important;
    letter-spacing: -0.01em;
    margin-bottom: 0.25rem;
    line-height: 1.2;
}
.logo-sub {
    font-size: 0.65rem;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    color: #6B6560 !important;
    font-weight: 500;
    margin-bottom: 2rem;
}


h1 {
    font-family: 'DM Serif Display', serif;
    font-size: 2rem;
    font-weight: 400;
    color: var(--ink) !important;
    letter-spacing: -0.02em;
    margin-bottom: 0.3rem;
    padding-bottom: 0;
}
.page-rule {
    height: 1px;
    background: linear-gradient(to right, var(--border), transparent);
    margin: 0.6rem 0 2rem;
    border: none;
}
h2, h3 {
    font-family: 'DM Sans', sans-serif;
    font-weight: 600;
    color: var(--ink) !important;
    font-size: 1rem;
    letter-spacing: 0.01em;
}


div[data-testid="stMetric"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1.4rem 1.6rem;
    position: relative;
    overflow: hidden;
}
div[data-testid="stMetric"]::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 3px; height: 100%;
    background: var(--accent-lt);
    border-radius: 8px 0 0 8px;
}
div[data-testid="stMetricLabel"], div[data-testid="stMetricLabel"] * {
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--ink-soft) !important;
    font-weight: 600;
}
div[data-testid="stMetricValue"], div[data-testid="stMetricValue"] * {
    font-family: 'DM Serif Display', serif;
    font-size: 2.2rem;
    color: var(--ink) !important;
    font-weight: 400;
    letter-spacing: -0.02em;
}


.stButton > button {
    background: var(--surface-alt);
    color: var(--ink) !important;
    border: 1px solid var(--border);
    border-radius: 4px;
    font-family: 'DM Sans', sans-serif;
    font-weight: 500;
    font-size: 0.85rem;
    padding: 0.6rem 1.2rem;
    letter-spacing: 0.02em;
    transition: all 0.15s ease;
    width: 100%;
}
.stButton > button:hover {
    background: var(--accent);
    color: #FFFFFF !important;
    border-color: var(--accent);
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.35);
}
.stButton > button:active { transform: translateY(0); }


.btn-danger .stButton > button {
    background: var(--surface);
    color: #E57373 !important;
    border: 1px solid #E57373;
}
.btn-danger .stButton > button:hover {
    background: #E57373;
    color: #1C1C1C !important;
}


.stTabs [data-baseweb="tab-list"] {
    gap: 0;
    border-bottom: 1px solid var(--border);
    background: transparent;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'DM Sans', sans-serif;
    font-size: 0.82rem;
    font-weight: 500;
    color: var(--ink-faint) !important;
    padding: 0.7rem 1.4rem;
    border-radius: 0;
    border-bottom: 2px solid transparent;
    background: transparent;
    letter-spacing: 0.03em;
    text-transform: uppercase;
}
.stTabs [aria-selected="true"] {
    color: var(--ink) !important;
    border-bottom: 2px solid var(--accent-lt) !important;
    background: transparent !important;
}
.stTabs [data-baseweb="tab-panel"] { padding-top: 1.8rem; }


div[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 8px;
    overflow: hidden;
    background: var(--surface);
    box-shadow: 0 1px 4px rgba(0,0,0,0.25);
}
div[data-testid="stDataFrame"] table { font-size: 0.83rem; }
div[data-testid="stDataFrame"] th {
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--ink-soft) !important;
    font-weight: 600;
    background: var(--surface-alt) !important;
}


div[data-testid="stForm"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 2rem;
    box-shadow: 0 1px 6px rgba(0,0,0,0.25);
}
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stDateInput input {
    border: 1px solid var(--border);
    border-radius: 4px;
    background: var(--surface-alt);
    font-family: 'DM Sans', sans-serif;
    font-size: 0.88rem;
    padding: 0.55rem 0.8rem;
    color: var(--ink) !important;
}
.stTextInput > div > div > input::placeholder,
.stNumberInput > div > div > input::placeholder {
    color: var(--ink-faint);
}
.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus {
    border-color: var(--accent-lt);
    box-shadow: 0 0 0 2px rgba(91,127,166,0.25);
    outline: none;
}
.stSelectbox [data-baseweb="select"] > div {
    border: 1px solid var(--border);
    border-radius: 4px;
    background: var(--surface-alt);
    font-size: 0.88rem;
}
.stSelectbox [data-baseweb="select"] > div:hover { border-color: var(--accent-lt); }
.stSelectbox [data-baseweb="select"] * { color: var(--ink) !important; }


label[data-testid="stWidgetLabel"] p,
label[data-testid="stWidgetLabel"],
.stTextInput label, .stSelectbox label, .stNumberInput label,
.stDateInput label, .stFileUploader label {
    font-size: 0.78rem;
    font-weight: 600;
    color: var(--ink-soft) !important;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 0.3rem;
}


button[kind="formSubmit"] {
    background: var(--accent) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 4px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    font-size: 0.85rem !important;
    padding: 0.65rem 1.4rem !important;
    letter-spacing: 0.03em !important;
    margin-top: 0.5rem;
}
button[kind="formSubmit"]:hover {
    background: var(--accent-lt) !important;
}


[data-testid="stFileUploaderDropzone"] {
    background: var(--surface-alt) !important;
    border: 1px dashed var(--border) !important;
}
[data-testid="stFileUploaderDropzone"] * { color: var(--ink-soft) !important; }


div[data-testid="stAlert"] {
    border-radius: 6px;
    border-left: 3px solid;
    font-size: 0.85rem;
}


div[data-testid="stSelectbox"] { margin-bottom: 0.8rem; }


hr { border: none; border-top: 1px solid var(--border); margin: 2rem 0; }


.stCaption, [data-testid="stCaptionContainer"] { color: var(--ink-faint) !important; font-size: 0.75rem; }


.section-label {
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    color: var(--ink-faint);
    font-weight: 600;
    margin: 2rem 0 1rem;
    padding-bottom: 0.4rem;
    border-bottom: 1px solid var(--border);
}


.tag {
    display: inline-block;
    padding: 0.15rem 0.6rem;
    border-radius: 100px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}
.tag-ok   { background: #1E3A28; color: #81C995; }
.tag-warn { background: #3A2E12; color: #FFB74D; }
.tag-muted{ background: #2A2A2A; color: #B8B3AC; }
"""