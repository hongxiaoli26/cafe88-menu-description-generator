import streamlit as st
import cohere

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Cafe 88 | Menu Generator",
    page_icon="🍽️",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Google Fonts ── */
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Root variables ── */
:root {
    --orange:    #E8611A;
    --orange-lt: #FF8C4B;
    --black:     #111111;
    --charcoal:  #1E1E1E;
    --card:      #242424;
    --border:    #333333;
    --white:     #FAFAFA;
    --muted:     #999999;
}

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--black) !important;
    color: var(--white) !important;
}

/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }

/* ── Main container ── */
.block-container {
    max-width: 680px !important;
    padding: 2rem 1.5rem 4rem !important;
}

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3rem 0 2rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 2.5rem;
}
.hero-eyebrow {
    font-family: 'DM Sans', sans-serif;
    font-size: 0.75rem;
    font-weight: 500;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: var(--orange);
    margin-bottom: 0.75rem;
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(2.4rem, 6vw, 3.4rem);
    font-weight: 900;
    line-height: 1.1;
    color: var(--white);
    margin: 0 0 0.5rem;
}
.hero-title span { color: var(--orange); }
.hero-subtitle {
    font-size: 0.95rem;
    color: var(--muted);
    font-weight: 300;
    letter-spacing: 0.02em;
}

/* ── Section label ── */
.field-label {
    font-size: 0.72rem;
    font-weight: 500;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--orange);
    margin-bottom: 0.35rem;
    display: block;
}

/* ── Input overrides ── */
input[type="text"],
input[type="password"],
textarea,
select,
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div > div {
    background-color: var(--card) !important;
    color: var(--white) !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.95rem !important;
    caret-color: var(--orange) !important;
}
input:focus, textarea:focus {
    border-color: var(--orange) !important;
    box-shadow: 0 0 0 2px rgba(232,97,26,0.18) !important;
    outline: none !important;
}

/* ── Selectbox dropdown ── */
[data-baseweb="select"] > div {
    background-color: var(--card) !important;
    border-color: var(--border) !important;
    border-radius: 6px !important;
}
[data-baseweb="popover"] * {
    background-color: var(--charcoal) !important;
    color: var(--white) !important;
}

/* ── Divider ── */
.divider {
    border: none;
    border-top: 1px solid var(--border);
    margin: 2rem 0;
}

/* ── Button ── */
.stButton > button {
    width: 100%;
    background: var(--orange) !important;
    color: var(--white) !important;
    border: none !important;
    border-radius: 6px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    font-size: 0.9rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    padding: 0.8rem 1.5rem !important;
    cursor: pointer !important;
    transition: background 0.2s, transform 0.1s !important;
}
.stButton > button:hover {
    background: var(--orange-lt) !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── Result card ── */
.result-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-left: 4px solid var(--orange);
    border-radius: 8px;
    padding: 1.75rem 1.5rem;
    margin-top: 1.75rem;
}
.result-card-title {
    font-family: 'Playfair Display', serif;
    font-size: 1rem;
    color: var(--orange);
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin-bottom: 1rem;
}
.result-card p {
    font-size: 0.97rem;
    line-height: 1.75;
    color: #E0E0E0;
    margin: 0;
}

/* ── Alerts ── */
.stAlert {
    border-radius: 6px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.9rem !important;
}

/* ── Tone pills ── */
.tone-hint {
    font-size: 0.78rem;
    color: var(--muted);
    margin-top: 0.3rem;
}

/* ── Footer tag ── */
.footer-tag {
    text-align: center;
    font-size: 0.72rem;
    color: var(--border);
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-top: 3rem;
}
.footer-tag span { color: var(--orange); }
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-eyebrow">Menu Description Writing Tool</div>
  <h1 class="hero-title">Cafe <span>88</span></h1>
  <p class="hero-subtitle">Turning ingredients into menu descriptions.</p>
</div>
""", unsafe_allow_html=True)

# ── Form ──────────────────────────────────────────────────────────────────────
st.markdown('<span class="field-label">🔑 Cohere API Key</span>', unsafe_allow_html=True)
api_key = st.text_input("", placeholder="Enter your Cohere API key…", type="password", label_visibility="collapsed")

st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

col1, col2 = st.columns([3, 2])
with col1:
    st.markdown('<span class="field-label">🍽️ Dish Name</span>', unsafe_allow_html=True)
    dish_name = st.text_input("", placeholder="e.g. Orange Chicken", label_visibility="collapsed")
with col2:
    st.markdown('<span class="field-label">🎭 Tone</span>', unsafe_allow_html=True)
    tone = st.selectbox("", ["Simple", "Warm", "Upscale", "Modern"], label_visibility="collapsed")

st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
st.markdown('<span class="field-label">🧂 Ingredients</span>', unsafe_allow_html=True)
ingredients = st.text_area("", placeholder="e.g. crispy chicken, orange sauce, garlic, ginger, scallions…", height=110, label_visibility="collapsed")

st.markdown("<div style='height:1.25rem'></div>", unsafe_allow_html=True)
generate = st.button("Generate Description →")

# ── Logic ─────────────────────────────────────────────────────────────────────
if generate:
    if not api_key or not dish_name or not ingredients:
        st.warning("Please fill in all fields before generating.")
    else:
        with st.spinner("Crafting your description…"):
            try:
                co = cohere.ClientV2(api_key)
                prompt = f"""You are helping write restaurant menu descriptions.
Write:
1. One clean and appealing menu description in English
2. One shorter version under 15 words

Dish name: {dish_name}
Ingredients: {ingredients}
Tone: {tone}

Rules:
- Sound natural and professional
- Do not overhype
- Keep the main description to 1-2 sentences
- Make it fit a real restaurant menu
"""
                response = co.chat(
                    model="command-a-03-2025",
                    messages=[{"role": "user", "content": prompt}]
                )
                output = response.message.content[0].text

                st.markdown(f"""
<div class="result-card">
  <div class="result-card-title">✦ Generated Description</div>
  <p>{output.replace(chr(10), '<br>')}</p>
</div>
""", unsafe_allow_html=True)

            except Exception as e:
                st.error(f"Something went wrong: {e}")

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer-tag">Cafe <span>88</span> · Menu Generator · Powered by Cohere</div>
""", unsafe_allow_html=True)