import streamlit as st
import numpy as np

st.set_page_config(page_title="The Sorting Hat · Daniel Dabach", page_icon="✦", layout="wide")

def html(content):
    st.html(content)

html("""
<style>
.stApp {background:radial-gradient(ellipse at 78% 10%,#481825,transparent 56%),#170f14;color:#faefdb}
header[data-testid=stHeader]{background:transparent}
.block-container{max-width:1090px;padding:4rem 5%}
.folio,.verdict,.ledger{font-family:Georgia,serif}
.folio{border-block:1px solid #886448;padding:18px 0;display:flex;align-items:center;justify-content:space-between}
.kicker{font:600 11px/1.6 system-ui;color:#e6bc81;letter-spacing:.17em;text-transform:uppercase}
.folio h1{font:normal clamp(36px,6vw,76px)/1.1 Georgia;color:#fff1d7;letter-spacing:-.045em;padding:8px 0}
.folio i,.note{color:#d5bdb4}
.folio svg{width:23%;max-width:180px;overflow:visible}
.spark{animation:shine 3s ease-in-out infinite alternate}
@keyframes shine{from{opacity:.25}to{opacity:1}}
@keyframes enter{from{opacity:0;transform:translateY(7px)}}
@keyframes fill{from{transform:scaleX(0)}}
.stats{display:grid;grid-template-columns:repeat(3,1fr);margin:10px 0 20px;animation:enter .55s ease-out}
.stats div{padding:0 12%;border-left:1px solid #60414a}
.stats div:first-child{padding-left:0;border:none}
.stats strong{display:block;font:normal clamp(25px,4vw,40px) Georgia;color:#ffdda3}
.stats small,.note{font:14px/1.55 system-ui;color:#ceb9b4}
.stats b{display:block;font:500 15px/1.6 system-ui}
.section{font:normal 27px Georgia;color:#fff1d7;margin-bottom:6px}
.stSlider label p,.stSlider [data-testid=stTickBar] span{color:#f6e6d9!important}
.stSlider [data-testid=stThumbValue]{color:#ffd79c!important}
.stButton button{background:transparent;color:#f1cca1;border:1px solid #906450;border-radius:4px}
.stButton button:hover{background:#572433;color:white}
.verdict{padding:34px 8%;background:linear-gradient(125deg,#78293a,#461523);border:1px solid #bb8756;outline:1px solid #bd8f5955;outline-offset:-7px;text-align:center;animation:enter .45s ease-out}
.verdict.other{background:linear-gradient(125deg,#263a48,#18212e)}
.house{font-size:clamp(32px,4vw,51px);margin:13px 0 6px}
.verdict i{color:#edd6c4;font-size:17px}
.score{font:normal 34px Georgia;margin-top:24px}
.track{background:#140b1280;height:7px;position:relative;margin:16px 0 10px}
.track:after{content:"";position:absolute;left:50%;top:-5px;height:17px;width:1px;background:white}
.track div{height:100%;background:#efbe79;transform-origin:left;animation:fill .6s ease-out}
.ledger{border-top:1px solid #876149;margin-top:18px;padding-top:25px}
.ledger table{width:100%;font:15px system-ui;margin:16px 0;color:#f6e6d9}
.ledger td,.ledger th{padding:13px 8px;border:none;border-bottom:1px solid #51353d;text-align:right}
.ledger th{color:#dcb381;font-weight:500}
.ledger :is(th,td):first-child{text-align:left}
.ledger tr:last-child td{background:#54202e;color:#ffdda3}
.params{display:grid;grid-template-columns:repeat(auto-fit,minmax(195px,1fr));gap:18px;margin:18px 0}
.params code{display:block;background:none;padding:0;color:#ffe3b5;font-size:15px}
@media(max-width:600px){.stats div{padding:0 6px}.stats small,.stats b{font-size:12px}.ledger table{font-size:12px}.ledger td,.ledger th{padding:10px 3px}.folio svg{width:20%}.kicker{font-size:9px}}
@media(prefers-reduced-motion:reduce){.spark,.stats,.verdict,.track div{animation:none}}
.folio,.ledger,.verdict,.stats,.note,.stSlider label p{font-family:"Segoe UI",Arial,sans-serif}
.folio,.verdict,.ledger{border:1px solid #98613f;border-radius:18px;padding:clamp(16px,3vw,36px);box-shadow:inset 0 2px 1px #ffedba33,0 18px 38px #09030880}
.folio{background:radial-gradient(circle at 84% 44%,#ffba5240,transparent 24%),repeating-linear-gradient(115deg,#ffffff04 0 1px,transparent 1px 5px),linear-gradient(125deg,#340d1b,#921d34 78%,#420916)}
.folio h1,.house,.section,.stats strong,.score{font-family:"Trebuchet MS","Segoe UI",sans-serif;font-weight:800;letter-spacing:-.045em;text-shadow:0 3px 1px #22071188}
.folio svg{filter:drop-shadow(0 7px 4px #210412);animation:drift 5s ease-in-out infinite}
@keyframes drift{50%{transform:translateY(-7px) rotate(3deg)}}
.stats{gap:10px}.stats div,.stats div:first-child,.params>div{padding:clamp(7px,1.6vw,20px);background:linear-gradient(145deg,#492430,#251721);border:1px solid #ffffff19;border-radius:13px;box-shadow:inset 0 1px #ffffff14,0 8px 19px #09040870}
.ledger{background:linear-gradient(145deg,#301a23,#1f141e)}
.verdict{background:radial-gradient(ellipse at top,#ad3545,#641027 55%,#330b1b);outline-offset:-8px}
.track,.track div{border-radius:20px}.track div{box-shadow:0 0 14px #ffae4e91}
@media(prefers-reduced-motion:reduce){.folio svg{animation:none}}
</style>
<div class="folio"><div><div class="kicker">Hogwarts &nbsp; / &nbsp; House Gryffindor</div>
<h1>The Sorting Hat</h1><i>Daniel Dabach &nbsp; · &nbsp; Python &amp; Keras</i></div>
<svg viewBox="0 0 180 155" fill="none" stroke="#e8bc7c" aria-hidden="true">
<circle cx="90" cy="77" r="70" opacity=".35"/><circle cx="90" cy="77" r="64" stroke-dasharray="1 5"/>
<path d="M12 127L166 32M14 32L168 127" stroke-width="2"/>
<path fill="#36101c" stroke-width="2" d="M15 114Q34 103 51 100L68 62L65 56Q84 19 133 24Q101 38 113 62L109 68L129 100Q181 112 157 118Q74 139 15 114Z"/>
<path d="M51 100Q90 116 129 100M55 91Q81 109 125 91M68 62L89 58M109 68L96 65M77 84Q94 91 109 78M69 69L85 73L76 68M103 46L86 51"/>
<path class="spark" fill="#ffe2ac" d="M42 40l3 11 10 3-10 3-3 11-3-11-10-3 10-3ZM139 65l2 7 7 2-7 2-2 7-2-7-7-2 7-2Z"/>
</svg></div>
<div class="stats"><div><strong>99%</strong><b>Test accuracy</b><small>Neural network</small></div>
<div><strong>1,000</strong><b>Students</b><small>80% train · 20% test</small></div>
<div><strong>37</strong><b>Parameters</b><small>6 hidden neurons</small></div></div>
""")

traits = {"Bravery & chivalry":85, "Dueling & defense":80, "Quidditch flying":75, "Cunning & ambition":35}
def reset():
    st.session_state.update(traits)

left, right = st.columns([1.12,1],gap="large")
with left:
    html('<div class="section">Student profile</div><div class="note">Rate each trait from 0 to 100 to see how the decision changes.</div>')
    a,b = st.columns(2)
    values = []
    for i,(label,default) in enumerate(traits.items()):
        if label not in st.session_state:
            st.session_state[label] = default
        values.append((a,b)[i//2].slider(label,0,100,key=label))
    st.button("Reset profile",on_click=reset)

bravery, dueling, quidditch, ambition = values
z = ((bravery - 55) * 0.09) + ((quidditch - 50) * 0.05) + ((dueling - 50) * 0.05) - ((ambition - 50) * 0.07)
prob = 1 / (1 + np.exp(-z))
yes = prob >= 0.5
with right:
    html(f"""
<div class="verdict {'' if yes else 'other'}" aria-live="polite">
<div class="kicker">✦ &nbsp; The hat’s decision &nbsp; ✦</div>
<div class="house">{'Gryffindor' if yes else 'Another house'}</div>
<i>{'“There’s a place for you at the scarlet table.”' if yes else '“Let’s see where else you might belong.”'}</i>
<div class="score">{prob:.1%}</div>Gryffindor probability
<div class="track"><div style="width:{prob:.5%}"></div></div>
<div class="note">Gryffindor at 50% or higher</div></div>
""")

html("""
<div class="ledger"><div class="section">Model comparison</div>
<div class="note">The neural network scored 21.5 percentage points above the majority baseline on the test set.</div>
<table><thead><tr><th>Model</th><th>Train</th><th>Test</th><th>Parameters</th></tr></thead>
<tbody><tr><td>Majority baseline</td><td>77.5%</td><td>77.5%</td><td>0</td></tr>
<tr><td>Logistic regression (Keras)</td><td>98.25%</td><td>98.5%</td><td>5</td></tr>
<tr><td>Gryffindor Net</td><td>98.9%</td><td>99%</td><td>37</td></tr></tbody></table>
<div class="note">These are reported training and test results. The interactive profile uses a fixed sigmoid formula, separate from the trained network.</div></div>
""")
params = {"Learning rate":"0.1","Epochs":100,"Hidden neurons":6,"Optimizer":"SGD","Hidden activation":"relu","Output activation":"sigmoid","Loss":"binary_crossentropy"}
html('<div class="ledger"><div class="section">Network settings</div><div class="params">'+
     ''.join(f'<div class="note">{k}<code>{v}</code></div>' for k,v in params.items())+'</div></div>')
