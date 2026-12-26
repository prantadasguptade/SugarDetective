# Import the os module.
# os helps Python read values from the computer environment.
import os
# Import load_dotenv from the python-dotenv package.
# This helps Python read values from the .env file.
from dotenv import load_dotenv
# Load the values written inside the .env file.
# After this line runs, Python can use the values from .env.
load_dotenv()
# Read the value of API_KEY.
# API_KEY is the name written inside the .env file.
# The value will be stored inside the variable named api_key.
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Check whether the API key was found.
# If it is missing, show a simple message.
if not GEMINI_API_KEY:
    print("GEMINI_API_KEY is missing. Please add it to your .env file.")
else:
    # If API_KEY is found, print the value.
    print("API Key Loaded:", GEMINI_API_KEY)

import google.genai as genai
import streamlit as st
from PIL import Image
client = genai.Client(api_key=GEMINI_API_KEY)
st.set_page_config(
    page_title="Sugar Detective",
    page_icon="🕵️",
    layout="wide",
)
st.markdown(
    """
    <style>
    .hero-box {
        padding: 1.5rem 2rem;
        border-radius: 14px;
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        color: #f8fafc;
        margin-bottom: 1.5rem;
    }
    .hero-box h1 {
        margin: 0;
        font-size: 2.2rem;
        color: #f8fafc;
    }
    .hero-box p {
        margin: 0.4rem 0 0 0;
        color: #cbd5e1;
        font-size: 1.05rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)
with st.sidebar:
    st.header("🕵️ About Sugar Detective")
    st.write(
        "Most Indian packaged food labels show sugar in **grams**, making it hard to visualize what you actually eat."
    )
    st.divider()
    st.subheader("Quick Sugar Reference")
    st.markdown(
        "- **1 teaspoon** ≈ 4g of sugar\n"
        "- **WHO Daily Limit:** 25g (~6 tsp)\n"
        "- **Hidden names:** Maltodextrin, dextrose, invert syrup, corn syrup"
    )
    st.divider()
    st.caption("Powered by Gemini Vision + Streamlit")
    st.caption("Created by Pranta Dasgupta")
    st.markdown("**Pranta Dasgupta**")
    st.link_button(
        "Connect on LinkedIn ↗",
        "https://www.linkedin.com/in/YOUR-LINKEDIN-USERNAME",
        use_container_width=True,
st.markdown(
    """
    <div class="hero-box">
        <h1>🕵️ Sugar Detective</h1>
        <p>Upload the back of any packaged food item to reveal teaspoons of sugar, WHO limit %, and hidden ingredients.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

photo = st.file_uploader("Upload an image of the back level of a food item", type=["jpg", "jpeg", "png"])
if photo is not None:
    image = Image.open(photo) 
    st.image(image, width=300, caption="Uploaded label")

    if st.button("Check Label", type="primary"):
                    prompt = (
                        "Read this Indian packaged food label image and reply in 4 short bullet points:\n"
                        "1. Total sugar per serving (in grams) AND convert it to teaspoons (divide by 4).\n"
                        "2. % of WHO daily sugar limit (25g/day).\n"
                        "3. Any hidden sugars (like maltodextrin, invert syrup, dextrose).\n"
                        "4. Simple verdict: Daily Safe / Occasional / Treat Only.\n"
                        "5.Reality Check:** State the exact number of teaspoons as a plain number on the last line like: `TEASPOONS: 3.5`"
                        " **Verdict:** Choose exactly one phrase — 🟢 Daily Safe / 🟡 Occasional / 🔴 Treat Only — with a 1-line reason."
                    )
                    response = client.models.generate_content( 
                    model= "gemini-3.1-flash-lite",
                    contents = [prompt, image], )
                    st.write(response.text)
else:
    st.warning("Please upload an image to analyze the sugar content.")
