import requests
import streamlit as st


# ==============================
# PAGE CONFIG
# ==============================

st.set_page_config(
    page_title="Customer Feedback Analyzer",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="collapsed"
)


BACKEND_URL = "http://127.0.0.1:8000/analyze"


# ==============================
# CUSTOM DESIGN
# ==============================
# Palette: one neutral base (slate) + one accent (indigo) + three
# semantic colors reserved ONLY for sentiment (green/rose/amber).
# Everything else — headers, cards, buttons — stays in the neutral/
# accent family so the page reads as one coherent product, not a
# rainbow of unrelated gradients.

st.markdown("""
<style>

:root {
    --bg: #0a0a0c;
    --surface: #17171b;
    --border: #2a2a30;
    --text: #ffffff;
    --text-muted: #a1a1aa;

    --accent: #818cf8;
    --accent-dark: #6366f1;
    --accent-soft: #23233a;

    --positive: #4ade80;
    --positive-bg: #10261a;
    --positive-border: #1e4a30;

    --negative: #f87171;
    --negative-bg: #2a1414;
    --negative-border: #4a2222;

    --neutral-tone: #fbbf24;
    --neutral-bg: #2a2210;
    --neutral-border: #4a3d1e;
}

body {
    font-family: -apple-system, "Segoe UI", Arial, sans-serif;
}

/* Force default Streamlit text to white across the app */
.stApp, .stApp p, .stApp span, .stApp label,
.stApp h1, .stApp h2, .stApp h3, .stApp h4,
.stApp .stMarkdown, .stApp .stCaption, .stApp small {
    color: var(--text) !important;
}

.stApp .stCaption, .stApp small, .stApp [data-testid="stCaptionContainer"] {
    color: var(--text-muted) !important;
}


/* Background */

.stApp {
    background: var(--bg);
}


/* Remove Streamlit branding */

#MainMenu { visibility:hidden; }
header { visibility:hidden; }
footer { visibility:hidden; }


/* Main width */

.block-container {
    max-width: 1100px;
    padding-top: 40px;
}


/* Hero */

.hero {
    background: var(--surface);
    padding: 40px;
    border-radius: 24px;
    border: 1px solid var(--border);
    box-shadow: 0 8px 24px rgba(30, 35, 51, 0.05);
    text-align: center;
    margin-bottom: 30px;
}

.hero-title {
    font-size: 44px;
    font-weight: 800;
    color: var(--text);
}

.hero-title span {
    color: var(--accent);
}

.hero-text {
    color: var(--text-muted);
    font-size: 17px;
    margin-top: 10px;
}


/* Input box */

textarea {
    border-radius: 16px !important;
    border: 1.5px solid var(--border) !important;
    padding: 18px !important;
    font-size: 16px !important;
    background: var(--surface) !important;
    color: var(--text) !important;
}

textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px var(--accent-soft) !important;
}


/* Button */

div.stButton > button {
    width: 100%;
    height: 58px;
    border-radius: 14px;
    border: none;
    font-size: 18px;
    font-weight: 700;
    color: white;
    background: var(--accent);
    box-shadow: 0 8px 20px rgba(79, 70, 229, 0.25);
    transition: 0.2s ease;
}

div.stButton > button:hover {
    background: var(--accent-dark);
    transform: translateY(-2px);
    box-shadow: 0 10px 24px rgba(79, 70, 229, 0.32);
    color: white;
}


/* Generic cards */

.card {
    background: var(--surface);
    padding: 22px;
    border-radius: 18px;
    border: 1px solid var(--border);
    text-align: left;
    color: var(--text);
    box-shadow: 0 6px 18px rgba(30, 35, 51, 0.04);
}


/* Metric styling */

div[data-testid="stMetric"] {
    background: var(--surface);
    padding: 18px;
    border-radius: 16px;
    border: 1px solid var(--border);
    box-shadow: 0 6px 18px rgba(30, 35, 51, 0.04);
}

div[data-testid="stMetricValue"] {
    font-size: 28px;
    color: var(--accent);
}

div[data-testid="stMetricLabel"] {
    color: var(--text-muted);
}


/* Sentiment-specific verdict boxes (only place color varies) */

.verdict-positive {
    background: var(--positive-bg);
    border: 1px solid var(--positive-border);
    color: var(--positive);
    border-radius: 16px;
    padding: 18px 20px;
    font-size: 15px;
    line-height: 1.5;
}

.verdict-negative {
    background: var(--negative-bg);
    border: 1px solid var(--negative-border);
    color: var(--negative);
    border-radius: 16px;
    padding: 18px 20px;
    font-size: 15px;
    line-height: 1.5;
}

.verdict-neutral {
    background: var(--neutral-bg);
    border: 1px solid var(--neutral-border);
    color: var(--neutral-tone);
    border-radius: 16px;
    padding: 18px 20px;
    font-size: 15px;
    line-height: 1.5;
}

.verdict-positive b, .verdict-negative b, .verdict-neutral b {
    display: block;
    font-size: 16px;
    margin-bottom: 4px;
}


/* Summary info boxes, restyled to match the neutral/accent system
   instead of Streamlit's default blue */

.summary-box {
    background: var(--accent-soft);
    border: 1px solid #d9dcfb;
    border-radius: 16px;
    padding: 16px 18px;
    color: var(--text);
}

.summary-box .label {
    color: var(--text-muted);
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin-bottom: 4px;
}

.summary-box .value {
    font-size: 17px;
    font-weight: 600;
}


/* Footer */

.footer {
    text-align: center;
    color: var(--text-muted);
    margin-top: 40px;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)



# ==============================
# HEADER
# ==============================


st.markdown("""
<div class="hero">

<div class="hero-title">
💬 Customer Feedback <span>Analyzer</span>
</div>

<div class="hero-text">
AI-powered customer review analysis using FastAPI + Groq + Llama
</div>

</div>

""", unsafe_allow_html=True)

# ==============================
# EXAMPLE REVIEWS
# ==============================

st.markdown("### ✨ Try an example review")

example1, example2, example3 = st.columns(3)

with example1:
    st.markdown(
        '<div class="card">🚚 Delivery was extremely fast and the product '
        'quality was amazing.</div>',
        unsafe_allow_html=True,
    )

with example2:
    st.markdown(
        '<div class="card">😐 Product is okay but the customer support '
        'needs improvement.</div>',
        unsafe_allow_html=True,
    )

with example3:
    st.markdown(
        '<div class="card">❌ The package arrived late and the item was '
        'damaged.</div>',
        unsafe_allow_html=True,
    )


# ==============================
# USER INPUT
# ==============================

st.markdown("### 📝 Enter Customer Review")


review = st.text_area(
    "",
    height=200,
    placeholder=
    "Example: The service was excellent and the staff was very helpful..."
)


st.write("")


analyze = st.button(
    "🚀 Analyze Review"
)



# ==============================
# ANALYSIS
# ==============================


if analyze:


    if review.strip() == "":

        st.warning(
            "⚠️ Please enter a customer review first."
        )

        st.stop()



    with st.spinner(
        "🤖 AI is analyzing the customer feedback..."
    ):


        try:

            response = requests.post(

                BACKEND_URL,

                json={
                    "text": review
                },

                timeout=60

            )


            if response.status_code != 200:


                st.error(
                    f"Backend Error: {response.status_code}"
                )

                st.code(response.text)

                st.stop()



            data = response.json()



        except requests.exceptions.ConnectionError:


            st.error(
                "❌ Cannot connect to FastAPI backend."
            )


            st.info(
                "Run your backend:\n\n"
                "python -m uvicorn src.api:app --reload"
            )


            st.stop()



        except Exception as e:


            st.error(
                "Something went wrong"
            )

            st.exception(e)

            st.stop()



    # ==============================
    # RESULTS
    # ==============================


    st.success(
        "✅ Analysis Completed Successfully!"
    )


    st.markdown("---")


    sentiment = data.get(
        "label",
        "unknown"
    ).lower()



    # Sentiment emoji

    sentiment_icon = {

        "positive":"😊",

        "negative":"😞",

        "neutral":"😐"

    }



    icon = sentiment_icon.get(
        sentiment,
        "🤖"
    )



    # ==============================
    # METRIC CARDS
    # ==============================


    col1, col2, col3 = st.columns(3)



    with col1:

        st.metric(

            "Sentiment",

            f"{icon} {data.get('label','N/A').capitalize()}"

        )



    with col2:

        score = data.get(
            "score",
            0
        )


        st.metric(

            "⭐ AI Score",

            f"{score}/5"

        )



    with col3:

        st.metric(

            "🏷 Main Theme",

            data.get(
                "theme",
                "N/A"
            ).capitalize()

        )



    st.write("")



    # ==============================
    # SCORE BAR
    # ==============================


    st.markdown(
        "### 📊 Customer Satisfaction Score"
    )


    st.progress(
        int(score) / 5
    )


    st.caption(
        f"AI confidence score: {score} out of 5"
    )



    st.write("")



    # ==============================
    # REVIEW SUMMARY
    # ==============================


    st.markdown(
        "### 📌 Analysis Summary"
    )


    summary_col1, summary_col2 = st.columns(2)



    with summary_col1:

        st.markdown(
            f"""
            <div class="summary-box">
                <div class="label">Detected Sentiment</div>
                <div class="value">{icon} {data.get('label','N/A').capitalize()}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )



    with summary_col2:

        st.markdown(
            f"""
            <div class="summary-box">
                <div class="label">Main Discussion Area</div>
                <div class="value">🏷 {data.get('theme','N/A').capitalize()}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

            # ==============================
    # SENTIMENT VERDICT CARD
    # ==============================

    st.markdown("---")

    st.markdown("### 🎯 AI Verdict")


    if sentiment == "positive":

        st.markdown(
            """
            <div class="verdict-positive">
                <b>😊 Positive Experience Detected</b>
                Customers appear satisfied with this experience.
                Keep maintaining this quality of service!
            </div>
            """,
            unsafe_allow_html=True,
        )


    elif sentiment == "negative":

        st.markdown(
            """
            <div class="verdict-negative">
                <b>😞 Negative Experience Detected</b>
                This feedback highlights possible areas that need improvement.
            </div>
            """,
            unsafe_allow_html=True,
        )


    else:

        st.markdown(
            """
            <div class="verdict-neutral">
                <b>😐 Neutral Feedback Detected</b>
                The customer experience seems balanced.
            </div>
            """,
            unsafe_allow_html=True,
        )



    # ==============================
    # ORIGINAL REVIEW DISPLAY
    # ==============================


    st.markdown("### 💬 Original Customer Review")


    st.markdown(
        f"""
        <div class="card">

        {review}

        </div>
        """,
        unsafe_allow_html=True
    )



    # ==============================
    # JSON DETAILS
    # ==============================


    with st.expander(
        "🔍 View Complete AI Response"
    ):

        st.json(data)



# ==============================
# FOOTER
# ==============================


st.markdown(
"""
<div class="footer">

Built with ❤️ using
<strong>Streamlit • FastAPI • Groq • Llama 3.3</strong>

</div>
""",
unsafe_allow_html=True
)