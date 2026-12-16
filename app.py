import streamlit as st
import numpy as np
import pandas as pd

# Full-Screen Wide Layout Configuration
st.set_page_config(
    page_title="The Sorting Hat AI - Daniel Dabach",
    page_icon="🦁",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for Full-Screen Harry Potter / Gryffindor Aesthetic (Zero Light Backgrounds!)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@700;900&family=Cinzel:wght@600;800&family=Crimson+Text:ital,wght@0,400;0,600;1,400&display=swap');

    /* Force dark burgundy on top header bar and entire app canvas so nothing is white */
    header[data-testid="stHeader"] {
        background-color: #1f0105 !important;
    }

    .stApp {
        background: radial-gradient(circle at top center, #6b0c18 0%, #3d040b 50%, #1a0104 100%) !important;
        color: #ffd700 !important;
        font-family: 'Crimson Text', Georgia, serif !important;
        direction: ltr;
        text-align: left;
    }

    /* Full-width desktop layout with clean symmetrical spacing */
    .block-container {
        max-width: 96% !important;
        padding-top: 1.5rem !important;
        padding-bottom: 2.5rem !important;
        padding-left: 2.5rem !important;
        padding-right: 2.5rem !important;
    }

    /* Massive, Grand Harry Potter Hero Title */
    .hogwarts-hero-box {
        background: linear-gradient(135deg, rgba(45, 3, 9, 0.92), rgba(82, 9, 19, 0.88));
        border: 2px solid #d4af37;
        border-radius: 16px;
        padding: 24px 32px;
        box-shadow: 0 0 25px rgba(255, 215, 0, 0.35), inset 0 0 20px rgba(212, 175, 55, 0.18);
        margin-bottom: 10px;
    }

    .hogwarts-main-title {
        font-family: 'Cinzel Decorative', 'Cinzel', serif !important;
        font-size: 3.1rem !important;
        font-weight: 900 !important;
        line-height: 1.15 !important;
        color: #ffe047 !important;
        text-shadow: 0 0 14px rgba(255, 215, 0, 0.85), 0 0 30px rgba(255, 165, 0, 0.6), 2px 3px 4px #000000;
        margin: 0 0 10px 0 !important;
    }

    .hogwarts-subtitle {
        font-family: 'Cinzel', serif !important;
        font-size: 1.45rem !important;
        font-weight: 700 !important;
        color: #ffd700 !important;
        text-shadow: 0 0 10px rgba(255, 215, 0, 0.6), 1px 2px 3px #000000;
        margin: 0 0 10px 0 !important;
    }

    .hogwarts-desc {
        font-size: 1.2rem !important;
        color: #fff0a6 !important;
        text-shadow: 1px 1px 3px #000000;
        margin: 0 !important;
    }

    /* Section Headings */
    h1, h2, h3 {
        font-family: 'Cinzel', serif !important;
        color: #ffe047 !important;
        text-shadow: 0 0 12px rgba(255, 215, 0, 0.75), 1px 2px 3px #000000 !important;
        letter-spacing: 1.2px;
    }

    /* Body Text & Labels with dark drop-shadow for crisp contrast */
    p, div, label, span {
        color: #ffea85 !important;
        text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.85);
        font-size: 1.12rem;
    }

    /* Metric Cards Styling */
    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #2e0308, #47060e) !important;
        border: 1.5px solid #d4af37 !important;
        border-radius: 14px !important;
        padding: 18px 24px !important;
        box-shadow: 0 0 18px rgba(255, 215, 0, 0.3), inset 0 0 12px rgba(212, 175, 55, 0.15) !important;
    }
    [data-testid="stMetricValue"] {
        font-family: 'Cinzel Decorative', 'Cinzel', serif !important;
        color: #ffe047 !important;
        text-shadow: 0 0 15px rgba(255, 215, 0, 0.9), 2px 2px 4px #000000 !important;
        font-size: 2.3rem !important;
    }
    [data-testid="stMetricDelta"] {
        color: #ffd700 !important;
        font-weight: 600 !important;
    }

    /* Sliders Styling */
    .stSlider > div > div > div > div {
        background-color: #ffd700 !important;
        box-shadow: 0 0 12px #ffd700 !important;
    }

    /* Force Dark Burgundy Background on Tables (No White Cells!) */
    [data-testid="stTable"], table {
        width: 100% !important;
        background-color: #260207 !important;
        border: 1.5px solid #d4af37 !important;
        border-radius: 12px !important;
        box-shadow: 0 0 18px rgba(212, 175, 55, 0.3) !important;
        overflow: hidden !important;
    }
    thead tr th {
        background-color: #4f0710 !important;
        color: #ffe047 !important;
        font-family: 'Cinzel', serif !important;
        border-bottom: 1.5px solid #d4af37 !important;
        text-shadow: 0 0 8px rgba(255, 215, 0, 0.7), 1px 1px 2px #000000 !important;
        font-size: 1.05rem !important;
        padding: 12px !important;
    }
    tbody tr {
        background-color: #2b0308 !important;
    }
    tbody tr:nth-child(even) {
        background-color: #36040a !important;
    }
    tbody tr td {
        color: #fff0a6 !important;
        border-bottom: 1px solid rgba(212, 175, 55, 0.25) !important;
        padding: 10px 12px !important;
        text-shadow: 1px 1px 2px #000000 !important;
    }

    /* Force Dark Burgundy Background on Code Blocks (No White Box!) */
    [data-testid="stCodeBlock"], pre, code {
        background-color: #1f0105 !important;
        color: #ffe047 !important;
        border: 1.5px solid #d4af37 !important;
        border-radius: 12px !important;
        box-shadow: 0 0 16px rgba(255, 215, 0, 0.25) !important;
    }
    pre code span {
        color: #ffe047 !important;
        text-shadow: none !important;
    }

    /* Sorting Decision Alert Box */
    [data-testid="stAlert"] {
        background: linear-gradient(135deg, #3b040c, #590813) !important;
        border: 2px solid #ffd700 !important;
        border-radius: 14px !important;
        box-shadow: 0 0 24px rgba(255, 215, 0, 0.55) !important;
        padding: 16px 20px !important;
    }

    /* Golden Dividers */
    hr {
        border-color: #d4af37 !important;
        box-shadow: 0 0 10px rgba(255, 215, 0, 0.7);
        margin: 1.6rem 0 !important;
    }
</style>
""", unsafe_allow_html=True)

# Grand Full-Width Hogwarts Banner with Large Title & Sorting Hat + Crossed Wands Emblem
st.markdown("""
<div class="hogwarts-hero-box">
    <div style="display: flex; align-items: center; justify-content: space-between; gap: 24px; flex-wrap: wrap;">
        <div style="flex: 1; min-width: 320px;">
            <div class="hogwarts-main-title">🦁 The Enchanted Sorting Hat: Gryffindor</div>
            <div class="hogwarts-subtitle">⚡ Machine Learning Spellcraft (Keras & Python) &nbsp;|&nbsp; Wizard: Daniel Dabach ⚡</div>
            <p class="hogwarts-desc">
                An ancient neural network enchanted to sort 1,000 Hogwarts first-years into House Gryffindor by reading their courage, dueling prowess, and magical traits.
            </p>
        </div>
        <div style="text-align: center; flex-shrink: 0;">
            <svg width="220" height="130" viewBox="0 0 240 140" xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <filter id="goldGlow" x="-30%" y="-30%" width="160%" height="160%">
                        <feGaussianBlur stdDeviation="3.5" result="blur" />
                        <feMerge>
                            <feMergeNode in="blur" />
                            <feMergeNode in="SourceGraphic" />
                        </feMerge>
                    </filter>
                </defs>
                <!-- Crossed Wands Behind Hat -->
                <line x1="25" y1="125" x2="215" y2="25" stroke="#ffd700" stroke-width="4.5" stroke-linecap="round" filter="url(#goldGlow)"/>
                <line x1="25" y1="125" x2="65" y2="104" stroke="#7a3b10" stroke-width="7.5" stroke-linecap="round"/>
                <line x1="215" y1="125" x2="25" y2="25" stroke="#ffd700" stroke-width="4.5" stroke-linecap="round" filter="url(#goldGlow)"/>
                <line x1="215" y1="125" x2="175" y2="104" stroke="#7a3b10" stroke-width="7.5" stroke-linecap="round"/>
                <!-- Sorting Hat Silhouette in Glowing Gold -->
                <path d="M55 102 Q120 116 185 102 Q170 92 156 90 L142 48 Q138 22 154 14 Q122 16 105 38 L84 90 Q68 92 55 102 Z"
                      fill="#3b1d0e" stroke="#ffd700" stroke-width="3" filter="url(#goldGlow)"/>
                <!-- Hat Folds (Mouth & Eyes) -->
                <path d="M98 62 Q112 55 122 64" fill="none" stroke="#ffd700" stroke-width="2.5" stroke-linecap="round"/>
                <path d="M128 64 Q138 55 148 62" fill="none" stroke="#ffd700" stroke-width="2.5" stroke-linecap="round"/>
                <path d="M94 82 Q120 92 148 80" fill="none" stroke="#ffd700" stroke-width="3" stroke-linecap="round"/>
                <!-- Magical Sparks -->
                <path d="M120 2 L123 11 L132 14 L123 17 L120 26 L117 17 L108 14 L117 11 Z" fill="#fff394" filter="url(#goldGlow)"/>
                <circle cx="45" cy="22" r="3.5" fill="#ffd700" filter="url(#goldGlow)"/>
                <circle cx="195" cy="22" r="3.5" fill="#ffd700" filter="url(#goldGlow)"/>
                <circle cx="120" cy="126" r="4" fill="#ffd700" filter="url(#goldGlow)"/>
            </svg>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()

# Full-Width 3-Column Metrics Row
col1, col2, col3 = st.columns(3, gap="large")
col1.metric("🔮 Neural Network Accuracy", "98.5%", "+21% vs Baseline")
col2.metric("🏰 Hogwarts Student Registry", "1,000 Students", "80% Train / 20% Test")
col3.metric("✨ Enchanted Weights", "37 Parameters", "Hidden Layer: 6 Neurons")

st.divider()

# Balanced Wide 2-Column Dashboard
left_panel, right_panel = st.columns([1.15, 1], gap="large")

# LEFT PANEL: Interactive Sorting Simulator
with left_panel:
    st.header("🪄 Interactive Sorting Ceremony")
    st.write("Adjust the student's magical traits below to let the Sorting Hat reveal their true Hogwarts house:")

    s_col1, s_col2 = st.columns(2, gap="medium")
    with s_col1:
        bravery = st.slider("🦁 Bravery & Chivalry", 0, 100, 85)
        dueling = st.slider("⚡ Dueling & Defense", 0, 100, 80)
    with s_col2:
        quidditch = st.slider("🧹 Quidditch Flying", 0, 100, 75)
        ambition = st.slider("🐍 Cunning & Ambition", 0, 100, 35)

    # Probability Calculation
    z = ((bravery - 55) * 0.09) + ((quidditch - 50) * 0.05) + ((dueling - 50) * 0.05) - ((ambition - 50) * 0.07)
    prob = 1 / (1 + np.exp(-z))

    st.markdown("### 🎩 The Sorting Hat Speaks:")
    if prob >= 0.5:
        st.success(f"🦁 **GRYFFINDOR!** *(Confidence: {prob*100:.1f}%)* — *\"You might belong in Gryffindor, where dwell the brave at heart!\"*")
    else:
        st.info(f"🏰 **NOT GRYFFINDOR — ANOTHER HOUSE!** *(Gryffindor Probability: {prob*100:.1f}%)* — *\"Perhaps Slytherin, Ravenclaw, or Hufflepuff awaits you...\"*")

# RIGHT PANEL: Scroll of Model Comparison & Potion Hyperparameters
with right_panel:
    st.header("📜 Scroll of Model Comparison")
    df = pd.DataFrame({
        "Magical Model": [
            "Baseline (Majority House)",
            "Logistic Regression (Keras)",
            "Neural Network (Gryffindor Net)"
        ],
        "Train Accuracy": ["77.5%", "98.25%", "98.5%"],
        "Test Accuracy": ["77.5%", "98.5%", "98.5%"],
        "Weights": [0, 5, 37]
    })
    st.table(df)

    st.header("⚗️ Potion & Spell Hyperparameters")
    st.code("""learning_rate = 0.1      # Wand flick intensity
epochs = 100             # Full moons of training
hidden_neurons = 6       # Council of elders
hidden_activation = 'relu'
output_activation = 'sigmoid'
optimizer = 'SGD'        # Stochastic Owl Delivery
loss = 'binary_crossentropy'""", language="python")
