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

# Custom CSS for Full-Screen Harry Potter / Gryffindor Burgundy & Glowing Gold Aesthetic
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;800&family=Crimson+Text:ital,wght@0,400;0,600;1,400&display=swap');

    /* Expand main container across the full screen width */
    .block-container {
        max-width: 96% !important;
        padding-top: 1.5rem !important;
        padding-bottom: 2rem !important;
        padding-left: 2.5rem !important;
        padding-right: 2.5rem !important;
    }

    /* Deep Burgundy Magical Background */
    .stApp {
        background: radial-gradient(circle at top center, #630b16 0%, #3a040a 55%, #1a0104 100%);
        color: #ffd700;
        font-family: 'Crimson Text', Georgia, serif;
        direction: ltr;
        text-align: left;
    }

    /* Glowing Golden Headings */
    h1, h2, h3 {
        font-family: 'Cinzel', serif !important;
        color: #ffdf4d !important;
        text-shadow: 0 0 12px rgba(255, 215, 0, 0.75), 0 0 25px rgba(218, 165, 32, 0.5);
        letter-spacing: 1.2px;
    }

    /* Glowing Golden Body Text & Labels */
    p, div, label, span {
        color: #ffe875 !important;
        text-shadow: 0 0 6px rgba(255, 215, 0, 0.35);
        font-size: 1.12rem;
    }

    /* Magical Panel Cards for Desktop Grid */
    .gryffindor-card {
        background: rgba(43, 3, 8, 0.78);
        border: 1.5px solid #d4af37;
        border-radius: 14px;
        padding: 20px 24px;
        box-shadow: 0 0 18px rgba(255, 215, 0, 0.22), inset 0 0 12px rgba(212, 175, 55, 0.12);
        margin-bottom: 1rem;
    }

    /* Metric Cards Styling */
    [data-testid="stMetric"] {
        background: rgba(43, 3, 8, 0.88);
        border: 1.5px solid #d4af37;
        border-radius: 12px;
        padding: 18px 22px;
        box-shadow: 0 0 16px rgba(255, 215, 0, 0.28), inset 0 0 10px rgba(212, 175, 55, 0.15);
    }
    [data-testid="stMetricValue"] {
        font-family: 'Cinzel', serif !important;
        color: #ffd700 !important;
        text-shadow: 0 0 14px rgba(255, 215, 0, 0.85);
        font-size: 2.2rem !important;
    }
    [data-testid="stMetricDelta"] {
        color: #ffec8b !important;
    }

    /* Sliders Styling */
    .stSlider > div > div > div > div {
        background-color: #ffd700 !important;
        box-shadow: 0 0 10px #ffd700;
    }

    /* Tables Styling */
    [data-testid="stTable"] {
        width: 100%;
        background-color: rgba(35, 2, 6, 0.88);
        border: 1.5px solid #d4af37;
        border-radius: 12px;
        box-shadow: 0 0 16px rgba(212, 175, 55, 0.25);
        overflow: hidden;
    }
    th {
        background-color: #4a060e !important;
        color: #ffd700 !important;
        font-family: 'Cinzel', serif !important;
        border-bottom: 1px solid #d4af37 !important;
        text-shadow: 0 0 8px rgba(255, 215, 0, 0.6);
        font-size: 1.05rem !important;
    }
    td {
        color: #ffe875 !important;
        border-bottom: 1px solid rgba(212, 175, 55, 0.2) !important;
    }

    /* Code Block Styling */
    [data-testid="stCodeBlock"] {
        border: 1.5px solid #d4af37;
        border-radius: 12px;
        box-shadow: 0 0 16px rgba(255, 215, 0, 0.22);
    }

    /* Alert Boxes (Sorting Decision) */
    [data-testid="stAlert"] {
        background-color: rgba(58, 5, 12, 0.92) !important;
        border: 2px solid #ffd700 !important;
        border-radius: 12px;
        box-shadow: 0 0 22px rgba(255, 215, 0, 0.5);
    }

    /* Golden Dividers */
    hr {
        border-color: #d4af37 !important;
        box-shadow: 0 0 10px rgba(255, 215, 0, 0.65);
        margin: 1.5rem 0 !important;
    }
</style>
""", unsafe_allow_html=True)

# Top Wide Header Row (Title & Subtitle on Left, Crossed Wands Crest on Right)
header_left, header_right = st.columns([4, 1], vertical_alignment="center")

with header_left:
    st.title("🦁 The Enchanted Sorting Hat: House Gryffindor")
    st.subheader("Machine Learning Spellcraft (Keras & Python) | By: Daniel Dabach ⚡")
    st.write("A neural network enchanted to predict the sorting of 1,000 Hogwarts students into House Gryffindor based on their wizardly traits and magical skills.")

with header_right:
    st.markdown("""
    <div style="text-align: center;">
        <svg width="190" height="95" viewBox="0 0 200 95" xmlns="http://www.w3.org/2000/svg">
            <defs>
                <filter id="goldGlow" x="-30%" y="-30%" width="160%" height="160%">
                    <feGaussianBlur stdDeviation="3.5" result="blur" />
                    <feMerge>
                        <feMergeNode in="blur" />
                        <feMergeNode in="SourceGraphic" />
                    </feMerge>
                </filter>
            </defs>
            <!-- Left Wand -->
            <line x1="20" y1="80" x2="170" y2="18" stroke="#d4af37" stroke-width="4.5" stroke-linecap="round" filter="url(#goldGlow)"/>
            <line x1="20" y1="80" x2="55" y2="66" stroke="#8b4513" stroke-width="7" stroke-linecap="round"/>
            <!-- Right Wand -->
            <line x1="180" y1="80" x2="30" y2="18" stroke="#d4af37" stroke-width="4.5" stroke-linecap="round" filter="url(#goldGlow)"/>
            <line x1="180" y1="80" x2="145" y2="66" stroke="#8b4513" stroke-width="7" stroke-linecap="round"/>
            <!-- Magical Sparks & Stars -->
            <circle cx="100" cy="18" r="5.5" fill="#fff7cc" filter="url(#goldGlow)"/>
            <path d="M100 4 L102.5 15 L114 18 L102.5 21 L100 32 L97.5 21 L86 18 L97.5 15 Z" fill="#ffd700" filter="url(#goldGlow)"/>
            <circle cx="60" cy="12" r="3" fill="#ffd700" filter="url(#goldGlow)"/>
            <circle cx="140" cy="12" r="3" fill="#ffd700" filter="url(#goldGlow)"/>
            <circle cx="100" cy="72" r="3.5" fill="#ffd700" filter="url(#goldGlow)"/>
        </svg>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# Full-Width 3-Column Metrics Row
col1, col2, col3 = st.columns(3, gap="large")
col1.metric("Neural Network Accuracy", "98.5%", "+21% vs Baseline")
col2.metric("Hogwarts Dataset", "1,000 Students", "80% Train / 20% Test")
col3.metric("Magical Weights", "37 Parameters", "Hidden Layer: 6 Neurons")

st.divider()

# Main Wide Workspace: 2 Balanced Side-by-Side Columns
left_panel, right_panel = st.columns([1.15, 1], gap="large")

# LEFT PANEL: Interactive Sorting Simulator spread across 2 inner columns
with left_panel:
    st.header("🪄 Interactive Sorting Simulator")
    st.write("Wave your wand and adjust the magical traits across the board to see the Sorting Hat's verdict:")

    s_col1, s_col2 = st.columns(2, gap="medium")
    with s_col1:
        bravery = st.slider("🦁 Bravery", 0, 100, 85)
        dueling = st.slider("⚡ Dueling Skills", 0, 100, 80)
    with s_col2:
        quidditch = st.slider("🧹 Quidditch Skills", 0, 100, 75)
        ambition = st.slider("🐍 Ambition", 0, 100, 35)

    # Probability Calculation (Simulating Model Weights)
    z = ((bravery - 55) * 0.09) + ((quidditch - 50) * 0.05) + ((dueling - 50) * 0.05) - ((ambition - 50) * 0.07)
    prob = 1 / (1 + np.exp(-z))

    st.markdown("### 🎩 The Sorting Hat's Verdict:")
    if prob >= 0.5:
        st.success(f"🦁 **GRYFFINDOR!** *(Sorting Probability: {prob*100:.1f}%)* — \"Where dwell the brave at heart!\"")
    else:
        st.info(f"🏰 **ANOTHER HOGWARTS HOUSE (Not Gryffindor)** *(Gryffindor Probability: {prob*100:.1f}%)*")

# RIGHT PANEL: Model Comparison Table & Hyperparameters
with right_panel:
    st.header("📜 Scroll of Model Comparison")
    df = pd.DataFrame({
        "Model": [
            "Baseline (Most Frequent Class)",
            "Logistic Regression (Keras)",
            "Neural Network (Gryffindor Net)"
        ],
        "Train Accuracy": ["77.5%", "98.25%", "98.5%"],
        "Test Accuracy": ["77.5%", "98.5%", "98.5%"],
        "Parameters": [0, 5, 37]
    })
    st.table(df)

    st.header("⚗️ Spell & Potion Hyperparameters")
    st.code("""learning_rate = 0.1      |  epochs = 100
hidden_neurons = 6       |  hidden_activation = 'relu'
output_activation = 'sigmoid'
optimizer = 'SGD'        |  loss = 'binary_crossentropy'""", language="python")
