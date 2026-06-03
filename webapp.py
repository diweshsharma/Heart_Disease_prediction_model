import numpy as np
import streamlit as st
import pickle
import plotly.graph_objects as go
import plotly.express as px

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CardioScan · Heart Risk Predictor",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Load model ────────────────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    return pickle.load(open("heartdisease.sav", "rb"))

model = load_model()

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0a0d14;
    color: #e8eaf0;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0a0d14; }
::-webkit-scrollbar-thumb { background: #2a3050; border-radius: 3px; }

/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 3rem 3rem; max-width: 1200px; }

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 2.5rem 0 2rem;
    position: relative;
}
.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, #ff4d6d22, #ff4d6d44);
    border: 1px solid #ff4d6d66;
    color: #ff8096;
    font-family: 'Syne', sans-serif;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    padding: 0.35rem 1rem;
    border-radius: 100px;
    margin-bottom: 1rem;
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.2rem, 5vw, 3.8rem);
    font-weight: 800;
    background: linear-gradient(135deg, #ffffff 30%, #ff8096 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0 0 0.6rem;
    line-height: 1.1;
}
.hero p {
    color: #8890aa;
    font-size: 1.05rem;
    font-weight: 300;
    max-width: 500px;
    margin: 0 auto;
    line-height: 1.65;
}

/* ── Section label ── */
.section-label {
    font-family: 'Syne', sans-serif;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #ff8096;
    margin-bottom: 0.9rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.section-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(to right, #ff4d6d33, transparent);
}

/* ── Cards ── */
.card {
    background: linear-gradient(145deg, #121826, #0e1420);
    border: 1px solid #1e2540;
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    transition: border-color 0.2s;
}
.card:hover { border-color: #2e3860; }

/* ── Streamlit widget overrides ── */
div[data-testid="stNumberInput"] input,
div[data-testid="stTextInput"] input {
    background: #0e1420 !important;
    border: 1px solid #1e2540 !important;
    border-radius: 10px !important;
    color: #e8eaf0 !important;
    font-family: 'DM Sans', sans-serif !important;
    padding: 0.55rem 0.9rem !important;
    transition: border-color 0.2s !important;
}
div[data-testid="stNumberInput"] input:focus,
div[data-testid="stTextInput"] input:focus {
    border-color: #ff4d6d88 !important;
    box-shadow: 0 0 0 3px #ff4d6d18 !important;
    outline: none !important;
}

div[data-testid="stSelectbox"] > div > div {
    background: #0e1420 !important;
    border: 1px solid #1e2540 !important;
    border-radius: 10px !important;
    color: #e8eaf0 !important;
}

div[data-testid="stSlider"] .stSlider > div { padding: 0; }

label, .stSelectbox label, .stNumberInput label, .stSlider label {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    color: #9aa0bb !important;
    margin-bottom: 0.25rem !important;
}

/* ── Result card ── */
.result-healthy {
    background: linear-gradient(135deg, #0d2b1d, #0a1f16);
    border: 1.5px solid #1a5c38;
    border-radius: 20px;
    padding: 2rem 2.5rem;
    text-align: center;
    animation: pulse-green 2s infinite;
}
.result-disease {
    background: linear-gradient(135deg, #2b0d14, #1f0a0e);
    border: 1.5px solid #6b1a28;
    border-radius: 20px;
    padding: 2rem 2.5rem;
    text-align: center;
    animation: pulse-red 2s infinite;
}
@keyframes pulse-green {
    0%, 100% { box-shadow: 0 0 0 0 #1a5c3833; }
    50% { box-shadow: 0 0 24px 4px #1a5c3833; }
}
@keyframes pulse-red {
    0%, 100% { box-shadow: 0 0 0 0 #6b1a2833; }
    50% { box-shadow: 0 0 24px 4px #6b1a2833; }
}
.result-emoji { font-size: 3.5rem; margin-bottom: 0.5rem; }
.result-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.5rem;
    font-weight: 700;
    margin-bottom: 0.4rem;
}
.result-subtitle { font-size: 0.9rem; color: #8890aa; font-weight: 300; }

/* ── Predict button ── */
div[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #ff4d6d, #c9374f) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    letter-spacing: 0.03em !important;
    padding: 0.75rem 2.5rem !important;
    width: 100% !important;
    cursor: pointer !important;
    transition: transform 0.15s, box-shadow 0.15s !important;
    box-shadow: 0 4px 20px #ff4d6d44 !important;
}
div[data-testid="stButton"] > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px #ff4d6d55 !important;
}
div[data-testid="stButton"] > button:active { transform: translateY(0) !important; }

/* ── Metric boxes ── */
.metric-box {
    background: #0e1420;
    border: 1px solid #1e2540;
    border-radius: 12px;
    padding: 0.6rem 0.4rem;
    text-align: center;
    overflow: hidden;
    min-width: 0;
}
.metric-box .val {
    font-family: 'Syne', sans-serif;
    font-size: clamp(0.85rem, 1.4vw, 1.3rem);
    font-weight: 700;
    color: #ff8096;
    line-height: 1.2;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}
.metric-box .lbl {
    font-size: clamp(0.55rem, 0.7vw, 0.68rem);
    color: #8890aa;
    margin-top: 0.3rem;
    letter-spacing: 0.03em;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

/* ── Divider ── */
hr { border: none; border-top: 1px solid #1e2540; margin: 1.5rem 0; }

/* ── Info tooltip style ── */
.tip {
    font-size: 0.75rem;
    color: #555e7a;
    font-style: italic;
    margin-top: -0.5rem;
    margin-bottom: 0.5rem;
}
</style>
""", unsafe_allow_html=True)


# ── Hero ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">🫀 Logistic Regression · ML Powered</div>
    <h1>CardioScan</h1>
    <p>Enter your clinical parameters below to get an instant heart disease risk assessment powered by machine learning.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)


# ── Layout: form | results ────────────────────────────────────────────────────
left, right = st.columns([1.1, 0.9], gap="large")

with left:
    # ── Patient Info ──────────────────────────────────────────────────────────
    st.markdown('<div class="section-label">👤 Patient Information</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        age = st.number_input("Age (years)", min_value=1, max_value=120, value=52, step=1)
    with c2:
        sex = st.selectbox("Biological Sex", ["Male", "Female"])
        sex_val = 1 if sex == "Male" else 0

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── Cardiac Symptoms ──────────────────────────────────────────────────────
    st.markdown('<div class="section-label">💓 Cardiac Symptoms</div>', unsafe_allow_html=True)

    cp = st.selectbox("Chest Pain Type", [
        "Asymptomatic (0)",
        "Typical Angina (1)",
        "Atypical Angina (2)",
        "Non-anginal Pain (3)",
    ])
    cp_val = int(cp.split("(")[1].replace(")", ""))

    exang = st.selectbox("Exercise Induced Angina", ["No", "Yes"])
    exang_val = 1 if exang == "Yes" else 0

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── Vitals & Lab Values ───────────────────────────────────────────────────
    st.markdown('<div class="section-label">🩺 Vitals & Lab Values</div>', unsafe_allow_html=True)

    c3, c4 = st.columns(2)
    with c3:
        trestbps = st.number_input("Resting BP (mm Hg)", min_value=60, max_value=250, value=120, step=1)
        chol     = st.number_input("Cholesterol (mg/dl)", min_value=50, max_value=600, value=200, step=1)
        fbs_raw  = st.selectbox("Fasting Blood Sugar > 120 mg/dl", ["No", "Yes"])
        fbs_val  = 1 if fbs_raw == "Yes" else 0
    with c4:
        thalach = st.number_input("Max Heart Rate", min_value=50, max_value=250, value=150, step=1)
        oldpeak = st.number_input("ST Depression (oldpeak)", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
        restecg = st.selectbox("Resting ECG", [
            "Normal (0)",
            "ST-T Abnormality (1)",
            "LV Hypertrophy (2)"
        ])
        restecg_val = int(restecg.split("(")[1].replace(")", ""))

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── Advanced Parameters ───────────────────────────────────────────────────
    st.markdown('<div class="section-label">⚙️ Advanced Parameters</div>', unsafe_allow_html=True)

    c5, c6, c7 = st.columns(3)
    with c5:
        slope = st.selectbox("Slope of ST", ["Upsloping (0)", "Flat (1)", "Downsloping (2)"])
        slope_val = int(slope.split("(")[1].replace(")", ""))
    with c6:
        ca = st.selectbox("Major Vessels (ca)", [0, 1, 2, 3, 4])
    with c7:
        thal = st.selectbox("Thalassemia", ["Unknown (0)", "Normal (1)", "Fixed Defect (2)", "Reversible Defect (3)"])
        thal_val = int(thal.split("(")[1].replace(")", ""))

    st.markdown("<br>", unsafe_allow_html=True)
    predict_clicked = st.button("🔍 Analyse Heart Risk")


# ── Right panel: results ──────────────────────────────────────────────────────
with right:
    st.markdown('<div class="section-label">📊 Risk Assessment</div>', unsafe_allow_html=True)

    input_vec = [
        float(age), float(sex_val), float(cp_val),
        float(trestbps), float(chol), float(fbs_val),
        float(restecg_val), float(thalach), float(exang_val),
        float(oldpeak), float(slope_val), float(ca), float(thal_val)
    ]

    arr = np.array(input_vec).reshape(1, -1)
    prob = model.predict_proba(arr)[0]        # [P(healthy), P(disease)]
    pred = model.predict(arr)[0]
    risk_pct = prob[1] * 100
    healthy_pct = prob[0] * 100

    if predict_clicked:
        if pred == 0:
            st.markdown(f"""
            <div class="result-healthy">
                <div class="result-emoji">💚</div>
                <div class="result-title" style="color:#4ade80;">Low Risk — Healthy</div>
                <div class="result-subtitle">No strong indicators of heart disease detected.</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="result-disease">
                <div class="result-emoji">❤️‍🩹</div>
                <div class="result-title" style="color:#ff6b6b;">Elevated Risk Detected</div>
                <div class="result-subtitle">Clinical parameters suggest possible heart disease. Consult a physician.</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

    # ── Probability gauge ─────────────────────────────────────────────────────
    gauge_color = "#ff4d6d" if risk_pct > 50 else "#4ade80"
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk_pct,
        number={"suffix": "%", "font": {"size": 32, "color": gauge_color, "family": "Syne"}},
        title={"text": "Disease Probability", "font": {"size": 13, "color": "#8890aa", "family": "DM Sans"}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "#2a3050", "tickfont": {"color": "#555e7a", "size": 10}},
            "bar": {"color": gauge_color, "thickness": 0.25},
            "bgcolor": "#0e1420",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 30], "color": "#0d2b1d"},
                {"range": [30, 60], "color": "#2b2610"},
                {"range": [60, 100], "color": "#2b0d14"},
            ],
            "threshold": {
                "line": {"color": "rgba(255,255,255,0.27)", "width": 2},
                "thickness": 0.75,
                "value": 50,
            },
        }
    ))
    fig_gauge.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=220,
        margin=dict(t=30, b=10, l=20, r=20),
        font={"family": "DM Sans"},
    )
    st.plotly_chart(fig_gauge, use_container_width=True)

    # ── Probability bars ──────────────────────────────────────────────────────
    fig_bar = go.Figure()
    fig_bar.add_trace(go.Bar(
        x=["Healthy", "Heart Disease"],
        y=[healthy_pct, risk_pct],
        marker_color=["#4ade80", "#ff4d6d"],
        marker_line_width=0,
        text=[f"{healthy_pct:.1f}%", f"{risk_pct:.1f}%"],
        textposition="outside",
        textfont={"color": ["#4ade80", "#ff4d6d"], "size": 13, "family": "Syne"},
    ))
    fig_bar.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=200,
        margin=dict(t=10, b=10, l=10, r=10),
        showlegend=False,
        xaxis={"tickfont": {"color": "#9aa0bb", "size": 12, "family": "DM Sans"}, "showgrid": False},
        yaxis={"visible": False, "range": [0, 120]},
        bargap=0.45,
    )
    st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    # ── Feature importance radar ──────────────────────────────────────────────
    st.markdown('<div class="section-label">🔬 Feature Influence</div>', unsafe_allow_html=True)

    coefs = model.coef_[0]
    feat_names = ["Age", "Sex", "Chest Pain", "Rest BP", "Cholesterol", "Blood Sugar",
                  "ECG", "Max HR", "Ex. Angina", "ST Depress.", "Slope", "Vessels", "Thal"]
    abs_coefs = np.abs(coefs)
    normalized = abs_coefs / abs_coefs.max()

    # Top 8 by absolute coefficient
    top_idx = np.argsort(abs_coefs)[::-1][:8]
    top_names = [feat_names[i] for i in top_idx]
    top_vals  = [float(normalized[i]) for i in top_idx]

    fig_radar = go.Figure(go.Scatterpolar(
        r=top_vals + [top_vals[0]],
        theta=top_names + [top_names[0]],
        fill="toself",
        fillcolor="rgba(255,77,109,0.12)",
        line=dict(color="#ff4d6d", width=2),
        marker=dict(color="#ff8096", size=5),
    ))
    fig_radar.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, showticklabels=False, gridcolor="#1e2540", linecolor="#1e2540"),
            angularaxis=dict(tickfont=dict(color="#9aa0bb", size=10, family="DM Sans"), gridcolor="#1e2540", linecolor="#1e2540"),
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=270,
        margin=dict(t=20, b=20, l=40, r=40),
        showlegend=False,
    )
    st.plotly_chart(fig_radar, use_container_width=True)


# ── Input summary bar ─────────────────────────────────────────────────────────
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown('<div class="section-label">📋 Current Input Summary</div>', unsafe_allow_html=True)

summary_labels = ["Age", "Sex", "CP Type", "Rest BP", "Cholesterol", "FBS", "ECG", "Max HR",
                  "Ex. Angina", "Old Peak", "Slope", "Vessels", "Thal"]
summary_vals   = [
    str(age), "M" if sex_val == 1 else "F", str(cp_val),
    str(trestbps), str(chol), str(fbs_val), str(restecg_val), str(thalach),
    str(exang_val), f"{oldpeak:.1f}", str(slope_val), str(ca), str(thal_val)
]

cols = st.columns(13)
for i, (col, lbl, val) in enumerate(zip(cols, summary_labels, summary_vals)):
    with col:
        st.markdown(f"""
        <div class="metric-box">
            <div class="val">{val}</div>
            <div class="lbl">{lbl}</div>
        </div>""", unsafe_allow_html=True)

st.markdown("""
<br>
<p style="text-align:center; color:#3a4060; font-size:0.75rem; font-family:'DM Sans',sans-serif;">
    ⚠️ For educational use only — not a substitute for professional medical advice.
</p>
<p style="text-align:center; color:#3a4060; font-size:0.75rem; font-family:'DM Sans',sans-serif;">
    © 2026 Diwesh · All rights reserved
</p>""", unsafe_allow_html=True)