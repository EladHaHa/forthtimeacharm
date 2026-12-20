import streamlit as st
import numpy as np

st.set_page_config(
    page_title="The Sorting Hat | Daniel Dabach",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)


def html(content):
    st.markdown(content, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# DESIGN
# ─────────────────────────────────────────────

html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700;800&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Inter:wght@300;400;500;600&display=swap');

:root {
    --gold: #d8b47a;
    --cream: #f5ead7;
    --muted: #bba9a5;
    --border: rgba(216,180,122,0.22);
}

/* APP BACKGROUND */

.stApp {
    background:
        radial-gradient(
            ellipse at 80% 5%,
            #481825 0%,
            transparent 55%
        ),
        radial-gradient(
            ellipse at 0% 90%,
            #30121c 0%,
            transparent 50%
        ),
        #140f13;

    color: var(--cream);
    font-family: 'Inter', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1180px;
    padding-top: 3.5rem;
    padding-bottom: 5rem;
    padding-left: 5%;
    padding-right: 5%;
}

#MainMenu, footer {
    visibility: hidden;
}

/* ANIMATIONS */

@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(18px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes floatHat {
    0%, 100% {
        transform: translateY(0px);
    }
    50% {
        transform: translateY(-8px);
    }
}

@keyframes sparkle {
    0%, 100% {
        opacity: 0.25;
    }
    50% {
        opacity: 1;
    }
}

@keyframes fillBar {
    from {
        transform: scaleX(0);
    }
    to {
        transform: scaleX(1);
    }
}

@keyframes reveal {
    from {
        opacity: 0;
        transform: scale(0.97);
    }
    to {
        opacity: 1;
        transform: scale(1);
    }
}

/* TOP NAVIGATION */

.topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 20px;
    border-bottom: 1px solid var(--border);
    animation: fadeUp 0.5s ease-out;
}

.brand {
    font-family: 'Cinzel', serif;
    font-size: 13px;
    font-weight: 600;
    color: var(--gold);
    letter-spacing: 3px;
}

.author {
    font-family: 'Inter', sans-serif;
    font-size: 13px;
    color: var(--muted);
}

/* HERO */

.hero {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 30px;
    padding: 38px 0 40px;
    animation: fadeUp 0.8s ease-out;
}

.hero-content {
    flex: 1;
}

.eyebrow {
    font-family: 'Inter', sans-serif;
    color: var(--gold);
    font-size: 11px;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 3px;
    margin-bottom: 12px;
}

.hero-title {
    font-family: 'Cinzel', serif;
    font-size: clamp(38px, 6vw, 74px);
    font-weight: 600;
    line-height: 1.15;
    letter-spacing: -2px;
    color: #f9eed9;
    margin-bottom: 10px;
}

.hero-subtitle {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 26px;
    font-weight: 500;
    font-style: italic;
    color: var(--gold);
    margin-bottom: 16px;
}

.hero-description {
    font-family: 'Inter', sans-serif;
    font-size: 15px;
    font-weight: 400;
    line-height: 1.85;
    color: var(--muted);
    max-width: 610px;
}

.hat-wrapper {
    width: 230px;
    flex-shrink: 0;
    animation: floatHat 6s ease-in-out infinite;
}

.hat-wrapper svg {
    width: 100%;
    overflow: visible;
}

.spark {
    animation: sparkle 3s ease-in-out infinite;
}

.spark-two {
    animation: sparkle 4s ease-in-out infinite;
    animation-delay: 1.3s;
}

/* METRICS */

.metrics-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    padding: 28px 0;
    margin-bottom: 28px;
    border-top: 1px solid var(--border);
    border-bottom: 1px solid var(--border);
    animation: fadeUp 0.9s ease-out;
}

.metric-item {
    padding: 0 12%;
    border-left: 1px solid var(--border);
    transition: transform 0.3s ease;
}

.metric-item:hover {
    transform: translateY(-4px);
}

.metric-item:first-child {
    padding-left: 0;
    border-left: none;
}

.metric-number {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 54px;
    font-weight: 600;
    line-height: 1.1;
    color: #f1d29f;
}

.metric-label {
    font-family: 'Inter', sans-serif;
    font-size: 14px;
    font-weight: 500;
    color: var(--cream);
    margin-top: 7px;
}

.metric-detail {
    font-size: 12px;
    color: var(--muted);
    margin-top: 6px;
}

.positive {
    color: #a9c5a0;
}

/* SECTIONS */

.section-number {
    font-family: 'Cinzel', serif;
    color: var(--gold);
    font-size: 12px;
    letter-spacing: 2px;
    margin-bottom: 8px;
}

.section-title {
    font-family: 'Cinzel', serif;
    font-weight: 500;
    font-size: 25px;
    color: var(--cream);
    margin-bottom: 8px;
}

.section-description {
    font-family: 'Inter', sans-serif;
    font-size: 14px;
    color: var(--muted);
    line-height: 1.7;
    margin-bottom: 15px;
}

.section-divider {
    height: 1px;
    background: var(--border);
    margin: 35px 0 28px;
}

/* SLIDERS */

.stSlider {
    padding-bottom: 7px;
}

.stSlider label p {
    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    color: #f2e6d6 !important;
}

.stSlider [data-testid="stThumbValue"] {
    color: #edc78c !important;
    font-weight: 600 !important;
}

.stSlider [data-testid="stTickBar"] {
    color: #a58f89 !important;
}

.stSlider [data-testid="stTickBar"] span {
    color: #a58f89 !important;
}

.stSlider [role="slider"] {
    background-color: #dfb879 !important;
    border: 2px solid #f0d3a4 !important;
    transition: box-shadow 0.25s ease;
}

.stSlider [role="slider"]:hover {
    box-shadow: 0 0 15px rgba(223,184,121,0.4);
}

/* RESET BUTTON */

.stButton button {
    background: transparent !important;
    color: #dcc097 !important;
    border: 1px solid #785044 !important;
    border-radius: 5px !important;
    padding: 8px 22px !important;
    transition: all 0.3s ease !important;
}

.stButton button p {
    color: #dcc097 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 13px !important;
}

.stButton button:hover {
    background: #54202b !important;
    border-color: #d8b47a !important;
    transform: translateY(-2px);
}

/* RESULT PANEL */

.result-card {
    position: relative;
    padding: 34px 8%;
    background:
        radial-gradient(
            ellipse at top,
            #792a3b,
            #451421 85%
        );
    border: 1px solid #ad8052;
    outline: 1px solid rgba(216,180,122,0.25);
    outline-offset: -8px;
    border-radius: 6px;
    text-align: center;
    animation: reveal 0.55s ease-out;
    overflow: hidden;
}

.result-card.other {
    background:
        radial-gradient(
            ellipse at top,
            #304658,
            #17222e 85%
        );
}

.result-label {
    font-family: 'Cinzel', serif;
    color: #e4c18b;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 3px;
}

.result-symbol {
    font-family: Georgia, serif;
    font-size: 27px;
    color: #e9c183;
    margin-top: 12px;
    animation: sparkle 4s ease-in-out infinite;
}

.result-house {
    font-family: 'Cinzel', serif;
    font-weight: 600;
    font-size: clamp(26px, 3.4vw, 43px);
    color: #fff0d4;
    margin: 8px 0;
}

.result-quote {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 21px;
    font-style: italic;
    line-height: 1.4;
    color: #e6cfc0;
    min-height: 56px;
}

.result-probability {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 48px;
    font-weight: 600;
    line-height: 1;
    color: #f7dca8;
    margin-top: 20px;
}

.probability-label {
    font-family: 'Inter', sans-serif;
    color: #d7c3b6;
    font-size: 12px;
    margin-top: 7px;
}

.progress-track {
    height: 7px;
    background: rgba(0,0,0,0.28);
    border-radius: 20px;
    margin-top: 22px;
    position: relative;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(
        90deg,
        #b48b51,
        #f2d397
    );
    border-radius: 20px;
    transform-origin: left;
    animation: fillBar 0.8s cubic-bezier(.22,1,.36,1);
}

.progress-track::after {
    content: "";
    position: absolute;
    width: 1px;
    height: 17px;
    left: 50%;
    top: -5px;
    background: rgba(255,255,255,0.8);
}

.progress-labels {
    display: flex;
    justify-content: space-between;
    font-family: 'Inter', sans-serif;
    font-size: 11px;
    color: #cab6aa;
    margin-top: 10px;
}

.threshold {
    font-size: 12px;
    color: #cab6aa;
    margin-top: 15px;
}

/* MODEL TABLE */

.model-table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 12px;
    font-family: 'Inter', sans-serif;
}

.model-table th {
    background: transparent !important;
    font-size: 11px;
    font-weight: 500;
    color: #cba975 !important;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    padding: 17px 14px;
    border: none !important;
    border-bottom: 1px solid #725040 !important;
    text-align: right;
}

.model-table td {
    background: transparent;
    padding: 20px 14px;
    font-size: 14px;
    color: #e1d5ca;
    border: none !important;
    border-bottom: 1px solid rgba(216,180,122,0.14) !important;
    text-align: right;
}

.model-table th:first-child,
.model-table td:first-child {
    text-align: left;
}

.model-table tr {
    transition: background 0.25s ease;
}

.model-table tbody tr:hover {
    background: rgba(216,180,122,0.06);
}

.model-table .best-model {
    background: rgba(128,40,54,0.28);
}

.model-table .best-model td {
    color: #f1d29f;
    font-weight: 500;
}

.model-name {
    font-weight: 500;
    margin-bottom: 4px;
}

.model-detail {
    font-size: 12px;
    font-weight: 400;
    color: #ab9692;
}

.best-tag {
    display: inline-block;
    background: rgba(216,180,122,0.12);
    border: 1px solid rgba(216,180,122,0.3);
    border-radius: 3px;
    color: #e6c18b;
    font-size: 10px;
    padding: 4px 8px;
    margin-left: 10px;
    letter-spacing: 0.5px;
}

.table-note {
    font-size: 12px;
    color: #ad9994;
    margin-top: 18px;
    line-height: 1.7;
}

/* HYPERPARAMETERS */

.parameter-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1px;
    background: rgba(216,180,122,0.14);
    border: 1px solid rgba(216,180,122,0.14);
    border-radius: 6px;
    overflow: hidden;
    margin-top: 15px;
}

.parameter {
    background: #21141b;
    padding: 24px 20px;
    transition: background 0.3s ease;
}

.parameter:hover {
    background: #321c25;
}

.parameter-name {
    font-family: 'Inter', sans-serif;
    font-size: 12px;
    color: #bba6a1;
    margin-bottom: 10px;
}

.parameter-value {
    font-family: 'Inter', sans-serif;
    font-size: 19px;
    font-weight: 500;
    color: #ecd0a0;
    overflow-wrap: anywhere;
}

.parameter-description {
    font-size: 11px;
    color: #a28e8a;
    line-height: 1.5;
    margin-top: 8px;
}

/* FOOTER */

.custom-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-top: 1px solid var(--border);
    margin-top: 50px;
    padding-top: 22px;
    font-size: 12px;
    color: #a38e89;
}

.footer-name {
    font-family: 'Cinzel', serif;
    color: #c4a477;
    letter-spacing: 1px;
}

/* MOBILE */

@media (max-width: 768px) {

    .block-container {
        padding-top: 3rem;
        padding-left: 6%;
        padding-right: 6%;
    }

    .hero {
        gap: 10px;
        padding: 26px 0;
    }

    .hero-title {
        font-size: 36px;
        letter-spacing: -1px;
    }

    .hero-subtitle {
        font-size: 21px;
    }

    .hero-description {
        font-size: 13px;
    }

    .hat-wrapper {
        width: 95px;
    }

    .metric-item {
        padding: 0 8px;
    }

    .metric-number {
        font-size: 34px;
    }

    .metric-label {
        font-size: 12px;
    }

    .metric-detail {
        font-size: 10px;
    }

    .parameter-grid {
        grid-template-columns: repeat(2, 1fr);
    }

    .parameter {
        padding: 16px 12px;
    }

    .parameter-value {
        font-size: 15px;
    }

    .model-table th,
    .model-table td {
        font-size: 11px;
        padding: 14px 4px;
        letter-spacing: 0px;
    }

    .model-detail {
        font-size: 10px;
    }

    .best-tag {
        display: none;
    }

    .author {
        font-size: 11px;
    }

    .brand {
        font-size: 11px;
        letter-spacing: 1px;
    }

    .custom-footer {
        flex-direction: column;
        gap: 10px;
    }
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation: none !important;
        transition: none !important;
    }
}

</style>
""")


# ─────────────────────────────────────────────
# NAVIGATION
# ─────────────────────────────────────────────

html("""
<div class="topbar">
    <div class="brand">✦ &nbsp; HOGWARTS</div>
    <div class="author">A project by Daniel Dabach</div>
</div>
""")


# ─────────────────────────────────────────────
# HERO
# ─────────────────────────────────────────────

html("""
<div class="hero">
    <div class="hero-content">
        <div class="eyebrow">Machine Learning · Python & Keras</div>
        <div class="hero-title">The Sorting Hat</div>
        <div class="hero-subtitle">Do you belong in Gryffindor?</div>
        <div class="hero-description">
            A machine learning project exploring how courage, ambition,
            dueling ability and flying skills influence the sorting of
            1,000 Hogwarts students. Create a student profile and discover
            what the Sorting Hat has to say.
        </div>
    </div>
    <div class="hat-wrapper">
        <svg viewBox="0 0 180 155" fill="none"
            xmlns="http://www.w3.org/2000/svg"
            stroke="#d8b47a">

            <circle cx="90" cy="77" r="70"
                stroke-width="0.7" opacity="0.35"/>

            <circle cx="90" cy="77" r="64"
                stroke-width="0.8"
                stroke-dasharray="1 5" opacity="0.6"/>

            <circle cx="90" cy="77" r="55"
                stroke-width="0.5" opacity="0.2"/>

            <path d="M12 127L166 32M14 32L168 127"
                stroke-width="1.8" opacity="0.7"/>

            <path d="M12 127L38 111M168 127L142 111"
                stroke-width="4" stroke-linecap="round"/>

            <path fill="#36101c" stroke-width="2"
                d="M15 114
                Q34 103 51 100
                L68 62
                L65 56
                Q84 19 133 24
                Q101 38 113 62
                L109 68
                L129 100
                Q181 112 157 118
                Q74 139 15 114Z"/>

            <path d="M51 100Q90 116 129 100"
                stroke-width="1.5"/>

            <path d="M55 91Q81 109 125 91"
                stroke-width="1.2"/>

            <path d="M68 62L89 58M109 68L96 65"
                stroke-width="1.5"/>

            <path d="M77 84Q94 91 109 78"
                stroke-width="1.5"/>

            <path d="M69 69L85 73L76 68M103 46L86 51"
                stroke-width="1.3"/>

            <path class="spark" fill="#ffe2ac"
                d="M42 40l3 11 10 3-10 3-3 11-3-11-10-3 10-3Z"/>

            <path class="spark-two" fill="#ffe2ac"
                d="M139 65l2 7 7 2-7 2-2 7-2-7-7-2 7-2Z"/>

            <path class="spark" fill="#ffe2ac"
                d="M88 4l2 7 7 2-7 2-2 7-2-7-7-2 7-2Z"/>

            <circle class="spark-two" cx="28" cy="82"
                r="1.6" fill="#ffe2ac"/>

            <circle class="spark" cx="147" cy="45"
                r="1.7" fill="#ffe2ac"/>

            <circle class="spark-two" cx="112" cy="137"
                r="1.5" fill="#ffe2ac"/>

        </svg>
    </div>
</div>
""")


# ─────────────────────────────────────────────
# MODEL METRICS
# ─────────────────────────────────────────────

html("""
<div class="metrics-row">

    <div class="metric-item">
        <div class="metric-number">99%</div>
        <div class="metric-label">Test Accuracy</div>
        <div class="metric-detail positive">
            +21.5 percentage points vs. baseline
        </div>
    </div>

    <div class="metric-item">
        <div class="metric-number">1,000</div>
        <div class="metric-label">Hogwarts Students</div>
        <div class="metric-detail">
            80% training · 20% testing
        </div>
    </div>

    <div class="metric-item">
        <div class="metric-number">37</div>
        <div class="metric-label">Trainable Parameters</div>
        <div class="metric-detail">
            6 hidden neurons
        </div>
    </div>

</div>
""")


# ─────────────────────────────────────────────
# STUDENT PROFILE
# ─────────────────────────────────────────────

defaults = {
    "bravery": 85,
    "dueling": 80,
    "quidditch": 75,
    "ambition": 35
}


def reset_profile():
    for key, value in defaults.items():
        st.session_state[key] = value


for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


left, right = st.columns([1.12, 1], gap="large")


with left:

    html("""
    <div class="section-number">01 &nbsp; / &nbsp; THE CEREMONY</div>
    <div class="section-title">Student Profile</div>
    <div class="section-description">
        Adjust the four traits below on a scale of 0 to 100.
        The Sorting Hat will update its decision automatically.
    </div>
    """)

    col1, col2 = st.columns(2, gap="medium")

    with col1:

        bravery = st.slider(
            "Bravery & Chivalry",
            min_value=0,
            max_value=100,
            key="bravery",
            help="Courage and willingness to stand up for others."
        )

        dueling = st.slider(
            "Dueling & Defense",
            min_value=0,
            max_value=100,
            key="dueling",
            help="Skill in magical combat and defensive spells."
        )

    with col2:

        quidditch = st.slider(
            "Quidditch Flying",
            min_value=0,
            max_value=100,
            key="quidditch",
            help="Flying ability and confidence on a broomstick."
        )

        ambition = st.slider(
            "Cunning & Ambition",
            min_value=0,
            max_value=100,
            key="ambition",
            help="Determination, strategy and personal ambition."
        )

    st.button(
        "↻  Reset profile",
        on_click=reset_profile
    )


# ─────────────────────────────────────────────
# ORIGINAL PREDICTION FORMULA
# ─────────────────────────────────────────────

z = (
    ((bravery - 55) * 0.09)
    + ((quidditch - 50) * 0.05)
    + ((dueling - 50) * 0.05)
    - ((ambition - 50) * 0.07)
)

prob = 1 / (1 + np.exp(-z))

percentage = prob * 100

is_gryffindor = prob >= 0.5


# ─────────────────────────────────────────────
# SORTING RESULT
# ─────────────────────────────────────────────

with right:

    if is_gryffindor:

        house = "Gryffindor"

        quote = (
            "“I see courage in your heart. "
            "The scarlet and gold await you.”"
        )

        card_class = ""

    else:

        house = "Another House"

        quote = (
            "“An interesting mind indeed. "
            "Your talents may flourish elsewhere.”"
        )

        card_class = "other"

    html(f"""
    <div class="result-card {card_class}" aria-live="polite">

        <div class="result-label">
            THE SORTING HAT SPEAKS
        </div>

        <div class="result-symbol">✦</div>

        <div class="result-house">
            {house}
        </div>

        <div class="result-quote">
            {quote}
        </div>

        <div class="result-probability">
            {percentage:.1f}%
        </div>

        <div class="probability-label">
            Gryffindor probability
        </div>

        <div class="progress-track">
            <div class="progress-fill"
                style="width: {percentage:.5f}%;">
            </div>
        </div>

        <div class="progress-labels">
            <span>0%</span>
            <span>50%</span>
            <span>100%</span>
        </div>

        <div class="threshold">
            Classification threshold · 50%
        </div>

    </div>
    """)


# ─────────────────────────────────────────────
# MODEL COMPARISON
# ─────────────────────────────────────────────

html("""
<div class="section-divider"></div>

<div class="section-number">
    02 &nbsp; / &nbsp; PERFORMANCE
</div>

<div class="section-title">
    Model Comparison
</div>

<div class="section-description">
    Three classification approaches evaluated on the same dataset,
    with 800 students used for training and 200 for testing.
</div>

<div style="overflow-x:auto;">
<table class="model-table">

    <thead>
        <tr>
            <th>Model</th>
            <th>Train Accuracy</th>
            <th>Test Accuracy</th>
            <th>Parameters</th>
        </tr>
    </thead>

    <tbody>

        <tr>
            <td>
                <div class="model-name">Baseline</div>
                <div class="model-detail">Majority class prediction</div>
            </td>
            <td>77.5%</td>
            <td>77.5%</td>
            <td>0</td>
        </tr>

        <tr>
            <td>
                <div class="model-name">Logistic Regression</div>
                <div class="model-detail">Keras · Single output neuron</div>
            </td>
            <td>98.25%</td>
            <td>98.5%</td>
            <td>5</td>
        </tr>

        <tr class="best-model">
            <td>
                <div class="model-name">
                    Gryffindor Net
                    <span class="best-tag">BEST RESULT</span>
                </div>
                <div class="model-detail">Neural network · 6 hidden neurons</div>
            </td>
            <td>98.9%</td>
            <td>99%</td>
            <td>37</td>
        </tr>

    </tbody>

</table>
</div>

<div class="table-note">
    The neural network correctly classified 198 of the 200 test students,
    outperforming the majority baseline by 21.5 percentage points.
</div>
""")


# ─────────────────────────────────────────────
# HYPERPARAMETERS
# ─────────────────────────────────────────────

html("""
<div class="section-divider"></div>

<div class="section-number">
    03 &nbsp; / &nbsp; CONFIGURATION
</div>

<div class="section-title">
    Network Hyperparameters
</div>

<div class="section-description">
    The configuration used to train the Gryffindor neural network.
</div>

<div class="parameter-grid">

    <div class="parameter">
        <div class="parameter-name">Learning Rate</div>
        <div class="parameter-value">0.1</div>
        <div class="parameter-description">
            Step size during optimization
        </div>
    </div>

    <div class="parameter">
        <div class="parameter-name">Epochs</div>
        <div class="parameter-value">100</div>
        <div class="parameter-description">
            Complete passes over training data
        </div>
    </div>

    <div class="parameter">
        <div class="parameter-name">Hidden Neurons</div>
        <div class="parameter-value">6</div>
        <div class="parameter-description">
            Neurons in the hidden layer
        </div>
    </div>

    <div class="parameter">
        <div class="parameter-name">Optimizer</div>
        <div class="parameter-value">SGD</div>
        <div class="parameter-description">
            Stochastic Gradient Descent
        </div>
    </div>

    <div class="parameter">
        <div class="parameter-name">Hidden Activation</div>
        <div class="parameter-value">ReLU</div>
        <div class="parameter-description">
            Rectified Linear Unit
        </div>
    </div>

    <div class="parameter">
        <div class="parameter-name">Output Activation</div>
        <div class="parameter-value">Sigmoid</div>
        <div class="parameter-description">
            Probability between 0 and 1
        </div>
    </div>

    <div class="parameter">
        <div class="parameter-name">Loss Function</div>
        <div class="parameter-value"
            style="font-size:15px;">
            binary_crossentropy
        </div>
        <div class="parameter-description">
            Binary classification loss
        </div>
    </div>

    <div class="parameter">
        <div class="parameter-name">Network Architecture</div>
        <div class="parameter-value">4 → 6 → 1</div>
        <div class="parameter-description">
            Input, hidden and output layers
        </div>
    </div>

</div>
""")


# ─────────────────────────────────────────────
# TECHNICAL DETAILS
# ─────────────────────────────────────────────

html("""
<div class="section-divider"></div>

<div class="section-number">
    04 &nbsp; / &nbsp; BEHIND THE MAGIC
</div>

<div class="section-title">
    How It Works
</div>

<div class="section-description">
    Each student is represented by four numerical features.
    The neural network processes these inputs through six hidden
    neurons using ReLU activation, followed by a single sigmoid
    output neuron for binary classification.
    <br><br>
    The network contains 30 parameters in the hidden layer and
    7 parameters in the output layer, giving a total of 37
    trainable parameters.
    <br><br>
    The interactive simulator uses a fixed sigmoid formula to
    demonstrate classification. The accuracy figures above are
    the reported results of the trained models.
</div>
""")


# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────

html("""
<div class="custom-footer">

    <div class="footer-name">
        ✦ &nbsp; Daniel Dabach
    </div>

    <div>
        Machine Learning Project &nbsp; · &nbsp; Python & Keras
    </div>

</div>
""")
