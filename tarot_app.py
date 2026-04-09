import streamlit as st
import random
import datetime

# --- 1. PAGE SETUP ---
st.set_page_config(page_title="Mystic AI Reader", page_icon="🔮", layout="centered")

# --- 2. THE COSMIC ENGINE (Stars + Golden Fonts) ---
# Generate 40 random stars for the background
sparkles_html = ""
for _ in range(40):
    top, left = random.randint(0, 100), random.randint(0, 100)
    delay, duration = random.uniform(0, 5), random.uniform(2, 5)
    sparkles_html += f'<div class="star" style="top: {top}%; left: {left}%; animation-delay: {delay}s; animation-duration: {duration}s;"></div>'

st.markdown(
    f"""
    <style>
    /* 1. Deep Purple Space Background */
    .stApp {{
        background: linear-gradient(180deg, #0f0c29, #302b63, #24243e);
        color: #FFD700;
    }}

    /* 2. Sparkling Stars Background */
    .star {{
        position: absolute;
        width: 3px;
        height: 3px;
        background: white;
        border-radius: 50%;
        box-shadow: 0 0 8px 1px #FFFFFF;
        opacity: 0;
        animation: twinkle infinite;
        z-index: 0;
    }}

    @keyframes twinkle {{
        0% {{ opacity: 0; transform: scale(0.5); }}
        50% {{ opacity: 1; transform: scale(1.1); }}
        100% {{ opacity: 0; transform: scale(0.5); }}
    }}

    /* 3. Golden Yellow Fonts for EVERYTHING */
    h1, h2, h3, label, p, .stMarkdown, .stRadio, div[data-baseweb="select"] span {{
        color: #FFD700 !important; /* Golden Yellow */
        text-shadow: 1px 1px 3px #000000;
    }}

    /* 4. Styling Input Boxes (Removed yellow box, kept neat) */
    .stTextInput input, .stDateInput input, div[data-baseweb="select"] > div {{
        background-color: #1a1a2e !important;
        color: white !important;
        border: none !important; /* Removes the yellow box */
        border-bottom: 1px solid rgba(255, 215, 0, 0.4) !important; /* Faint gold bottom line */
        border-radius: 0px !important;
        box-shadow: none !important;
    }}

    /* 5. Major Arcana Design Line */
    .design-line {{
        font-size: 3rem;
        text-align: center;
        margin-bottom: 5px;
    }}
    </style>
    <div class="stars-container">{sparkles_html}</div>
    """,
    unsafe_allow_html=True
)

# --- 3. DATA & LOGIC ---
tarot_deck = {
    "The Fool 🃏": "New beginnings, innocence, spontaneity.",
    "The Magician 🪄": "Manifestation, resourcefulness, power.",
    "The High Priestess 🌙": "Intuition, sacred knowledge, subconscious.",
    "The Empress 🌿": "Femininity, beauty, nature, abundance.",
    "The Emperor 🏛️": "Authority, structure, foundation.",
    "The Devil 👹": "Shadow self, attachment, restriction.",
    "The Sun ☀️": "Positivity, fun, warmth, success.",
    "The Star ⭐": "Hope, faith, purpose, renewal."
}

def calculate_life_path(date_obj):
    date_str = date_obj.strftime("%Y%m%d")
    total = sum(int(digit) for digit in date_str)
    while total > 9 and total not in [11, 22, 33]:
        total = sum(int(digit) for digit in str(total))
    return total

# --- 4. UI STRUCTURE ---

# Your Specific Major Arcana Design Line
st.markdown("<div class='design-line'>☀️ &nbsp; 👹 &nbsp; 🃏 &nbsp; 🌿</div>", unsafe_allow_html=True)

st.title("🔮 Mystic AI Reader")
st.write("Uncover your Life Path and seek guidance from the Universe.")

# User Inputs in Columns
col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Enter your name:")
    gender = st.radio("Select Gender:", ("Male", "Female", "Other"))

with col2:
    # Set to DD/MM/YYYY
    birthdate = st.date_input("Your Birth Date:", 
                             min_value=datetime.date(1920, 1, 1),
                             format="DD/MM/YYYY")
    topic = st.selectbox("Choose your Topic:", 
                         ("Relationship", "Career", "Finance", "Health", "Kids"))

# Question box based on topic
question = st.text_input(f"What specific {topic} question do you have?")

# Button
if st.button("Reveal Insights"):
    if name and question:
        st.divider()
        
        # Numerology
        lp = calculate_life_path(birthdate)
        st.subheader(f"🔢 {name}'s Life Path: {lp}")
        st.write(f"As a {gender}, your journey through {topic} is illuminated by this number.")
        
        # Tarot
        card, meaning = random.choice(list(tarot_deck.items()))
        st.subheader(f"🎴 Your Tarot Card: {card}")
        st.info(f"**The Universe's Answer:** {meaning}")
        st.balloons() 
    else:
        st.warning("Please enter your name and question to begin.")