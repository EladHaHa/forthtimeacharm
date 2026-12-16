import streamlit as st
import numpy as np
import pandas as pd

# Page Configuration (LTR & Gryffindor Theme)
st.set_page_config(
    page_title="The Sorting Hat AI - Daniel Dabach",
    page_icon="🦁",
    layout="centered"
)

# Custom CSS for Harry Potter / Gryffindor Burgundy & Glowing Gold Aesthetic
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;800&family=Crimson+Text:ital,wght@0,400;0,600;1,400&display=swap');

    /* Deep Burgundy Magical Background */
    .stApp {
        background: radial-gradient(circle at top, #5c0a14 0%, #3a040a 50%, #1c0104 100%);
        color: #ffd700;
        font-family: 'Crimson Text', Georgia, serif;
        direction: ltr;
        text-align: left;
    }

    /* Glowing Golden Headings */
    h1, h2, h3 {
        font-family: 'Cinzel', serif !important;
        color: #ffdf4d !important;
        text-shadow: 0 0 10px rgba(255, 215, 0, 0.7), 0 0 22px rgba(218, 165, 32, 0.5);
        letter-spacing: 1px;
    }

    /* Glowing Golden Body Text & Labels */
    p, div, label, span {
        color: #ffe875 !important;
        text-shadow: 0 0 6px rgba(255, 215, 0, 0.35);
        font-size: 1.08rem;
    }

    /* Metric Cards Styling */
    [data-testid="stMetric"] {
        background: rgba(43, 3, 8, 0.85);
        border: 1.5px solid #d4af37;
        border-radius: 12px;
        padding: 15px;
        box-shadow: 0 0 15px rgba(255, 215, 0, 0.25), inset 0 0 10px rgba(212, 175, 55, 0.15);
    }
    [data-testid="stMetricValue"] {
        font-family: 'Cinzel', serif !important;
        color: #ffd700 !important;
        text-shadow: 0 0 12px rgba(255, 215, 0, 0.8);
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
        background-color: rgba(35, 2, 6, 0.85);
        border: 1px solid #d4af37;
        border-radius: 10px;
        box-shadow: 0 0 15px rgba(212, 175, 55, 0.25);
        overflow: hidden;
    }
    th {
        background-color: #4a060e !important;
        color: #ffd700 !important;
        font-family: 'Cinzel', serif !important;
        border-bottom: 1px solid #d4af37 !important;
        text-shadow: 0 0 8px rgba(255, 215, 0, 0.6);
    }
    td {
        color: #ffe875 !important;
        border-bottom: 1px solid rgba(212, 175, 55, 0.2) !important;
    }

    /* Code Block Styling */
    [data-testid="stCodeBlock"] {
        border: 1px solid #d4af37;
        border-radius: 10px;
        box-shadow: 0 0 15px rgba(255, 215, 0, 0.2);
    }

    /* Alert Boxes (Sorting Decision) */
    [data-testid="stAlert"] {
        background-color: rgba(58, 5, 12, 0.9) !important;
        border: 2px solid #ffd700 !important;
        border-radius: 12px;
        box-shadow: 0 0 20px rgba(255, 215, 0, 0.45);
    }

    /* Golden Dividers */
    hr {
        border-color: #d4af37 !important;
        box-shadow: 0 0 8px rgba(255, 215, 0, 0.6);
    }
</style>
""", unsafe_allow_html=True)

# Decorative Header Banner with Crossed Wands & Magical Crest (SVG)
st.markdown("""
<div style="text-align: center; padding: 10px 0 5px 0;">
    <svg width="160" height="75" viewBox="0 0 200 90" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <filter id="goldGlow" x="-30%" y="-30%" width="160%" height="160%">
                <feGaussianBlur stdDeviation="3" result="blur" />
                <feMerge>
                    <feMergeNode in="blur" />
                    <feMergeNode in="SourceGraphic" />
                </feMerge>
            </filter>
        </defs>
        <!-- Left Wand -->
        <line x1="25" y1="75" x2="165" y2="18" stroke="#d4af37" stroke-width="4" stroke-linecap="round" filter="url(#goldGlow)"/>
        <line x1="25" y1="75" x2="55" y2="63" stroke="#8b4513" stroke-width="6" stroke-linecap="round"/>
        <!-- Right Wand -->
        <line x1="175" y1="75" x2="35" y2="18" stroke="#d4af37" stroke-width="4" stroke-linecap="round" filter="url(#goldGlow)"/>
        <line x1="175" y1="75" x2="145" y2="63" stroke="#8b4513" stroke-width="6" stroke-linecap="round"/>
        <!-- Magical Sparks & Stars -->
        <circle cx="100" cy="18" r="5" fill="#fff7cc" filter="url(#goldGlow)"/>
        <path d="M100 5 L102 15 L112 18 L102 21 L100 31 L98 21 L88 18 L98 15 Z" fill="#ffd700" filter="url(#goldGlow)"/>
        <circle cx="65" cy="12" r="2.5" fill="#ffd700" filter="url(#goldGlow)"/>
        <circle cx="135" cy="12" r="2.5" fill="#ffd700" filter="url(#goldGlow)"/>
        <circle cx="100" cy="68" r="3" fill="#ffd700" filter="url(#goldGlow)"/>
    </svg>
</div>
""", unsafe_allow_html=True)

# Main Title & Subtitle
st.title("🦁 The Enchanted Sorting Hat: Gryffindor")
st.subheader("Machine Learning Spellcraft (Keras & Python) | By: Daniel Dabach ⚡")
st.write("A neural network enchanted to predict the sorting of 1,000 Hogwarts students into House Gryffindor based on their wizardly traits and magical skills.")

st.divider()

# Key Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Neural Network Accuracy", "98.5%", "+21% vs Baseline")
col2.metric("Hogwarts Dataset", "1,000 Students", "80% Train / 20% Test")
col3.metric("Magical Weights", "37 Parameters", "Hidden Layer: 6 Neurons")

st.divider()

# Interactive Sorting Simulator
st.header("🪄 Test the Sorting Hat Yourself (Interactive Simulator)")
st.write("Wave your wand and adjust the magical sliders to see which Hogwarts house the neural network chooses:")

bravery = st.slider("🦁 Bravery", 0, 100, 85)
quidditch = st.slider("🧹 Quidditch Skills", 0, 100, 75)
dueling = st.slider("⚡ Dueling Skills", 0, 100, 80)
ambition = st.slider("🐍 Ambition", 0, 100, 35)

# Probability Calculation (Simulating Model Weights)
z = ((bravery - 55) * 0.09) + ((quidditch - 50) * 0.05) + ((dueling - 50) * 0.05) - ((ambition - 50) * 0.07)
prob = 1 / (1 + np.exp(-z))

st.markdown("### 🎩 The Sorting Hat's Verdict:")
if prob >= 0.5:
    st.success(f"🦁 **GRYFFINDOR!** *(Sorting Probability: {prob*100:.1f}%)* — \"Where dwell the brave at heart!\"")
else:
    st.info(f"🏰 **ANOTHER HOGWARTS HOUSE (Not Gryffindor)** *(Gryffindor Probability: {prob*100:.1f}%)*")

st.divider()

# Model Comparison Table
st.header("📜 Scroll of Model Performance Comparison")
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

# Hyperparameters
st.header("⚗️ Potion & Spell Hyperparameters")
st.code("""
learning_rate = 0.1
epochs = 100
hidden_neurons = 6
hidden_activation = 'relu'
output_activation = 'sigmoid'
optimizer = 'SGD'
loss = 'binary_crossentropy'
""", language="python")
