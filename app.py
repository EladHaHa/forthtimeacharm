import streamlit as st
import numpy as np
import pandas as pd

# הגדרות עמוד ועיצוב מימין לשמאל
st.set_page_config(page_title="מצנפת המיון - דניאל דבאח", page_icon="🦁", layout="centered")

st.markdown("""
<style>
    .stApp {
        direction: rtl;
        text-align: right;
    }
    h1, h2, h3, p, div, label {
        text-align: right !important;
    }
</style>
""", unsafe_allow_html=True)

# כותרת ראשית
st.title("🦁 מצנפת המיון הממוחשבת: גריפינדור")
st.subheader("פרויקט למידת מכונה (Keras & Python) | מאת: דניאל דבאח ⚡")
st.write("מודל רשת נוירונים החוזה שיבוץ של 1,000 תלמידי הוגוורטס לבית גריפינדור על בסיס תכונות אישיות וכישורים.")

st.divider()

# מדדים מרכזיים
col1, col2, col3 = st.columns(3)
col1.metric("דיוק רשת הנוירונים", "98.5%", "+21% מה-Baseline")
col2.metric("גודל מאגר הנתונים", "1,000 תלמידים", "80% Train / 20% Test")
col3.metric("משקולות ברשת", "37 פרמטרים", "שכבה חבויה: 6 נוירונים")

st.divider()

# סימולטור אינטראקטיבי
st.header("🧙‍♂️ נסו את המודל בעצמכם (סימולטור מיון)")
st.write("הזיזו את המחוונים כדי לבדוק לאיזה בית הרשת תשבץ את התלמיד:")

bravery = st.slider("אומץ (Bravery)", 0, 100, 85)
quidditch = st.slider("כישורי קווידיץ' (Quidditch Skills)", 0, 100, 75)
dueling = st.slider("דו-קרב קוסמים (Dueling Skills)", 0, 100, 80)
ambition = st.slider("שאפתנות (Ambition)", 0, 100, 35)

# חישוב ההסתברות (סימולציה של משקולות המודל)
z = ((bravery - 55) * 0.09) + ((quidditch - 50) * 0.05) + ((dueling - 50) * 0.05) - ((ambition - 50) * 0.07)
prob = 1 / (1 + np.exp(-z))

st.markdown("### החלטת הרשת:")
if prob >= 0.5:
    st.success(f"🦁 **גריפינדור!** (הסתברות: {prob*100:.1f}%)")
else:
    st.info(f"🏰 **בית אחר (לא גריפינדור)** (הסתברות לגריפינדור: {prob*100:.1f}%)")

st.divider()

# טבלת השוואת מודלים
st.header("📊 השוואת ביצועי המודלים")
df = pd.DataFrame({
    "מודל": ["Baseline (מחלקה נפוצה)", "רגרסיה לוגיסטית (Keras)", "רשת נוירונים (Neural Network)"],
    "דיוק באימון (Train)": ["77.5%", "98.25%", "98.5%"],
    "דיוק בבדיקה (Test)": ["77.5%", "98.5%", "98.5%"],
    "מספר פרמטרים": [0, 5, 37]
})
st.table(df)

# היפר-פרמטרים
st.header("⚙️ היפר-פרמטרים של המודל הסופי")
st.code("""
learning_rate = 0.1
epochs = 100
hidden_neurons = 6
hidden_activation = 'relu'
output_activation = 'sigmoid'
optimizer = 'SGD'
loss = 'binary_crossentropy'
""", language="python")
