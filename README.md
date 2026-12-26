# 🕵️ Sugar Detective

[![Live App](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://sugardetective.streamlit.app/)

An AI-powered web app that turns confusing Indian packaged food labels into plain-English teaspoon counts, WHO daily limit percentages, and hidden-sugar alerts.

Built with **Streamlit** and **Gemini Vision** (`gemini-3.1-flash-lite`) to solve a real everyday problem: nutrition labels list sugar in *grams*, making it hard to visualize how much sugar you're actually eating.

---

## ✨ Features

- **Image-to-Insight Label Scanning:** Upload a photo (`.jpg`, `.jpeg`, `.png`) of the back of any packaged food item.
- **Grams → Teaspoons Conversion:** Instantly translates sugar per serving into teaspoons (`1 tsp ≈ 4g`).
- **WHO Daily Limit Check:** Shows what percentage of the recommended **25g/day (~6 tsp)** limit one serving uses up.
- **Hidden Sugar Detection:** Flags disguised sugars like *maltodextrin*, *dextrose*, *invert syrup*, and *corn syrup*.
- **Traffic-Light Verdict:** Gives a quick **🟢 Daily Safe / 🟡 Occasional / 🔴 Treat Only** rating with a one-line reason.
- **Built-in Reference Sidebar:** Quick sugar conversion guide and creator info.

---

## 🛠️ Tech Stack

- **Frontend / App Framework:** [Streamlit](https://streamlit.io/)
- **Multimodal AI:** Google Gemini API (`google-genai`, model `gemini-3.1-flash-lite`)
- **Image Handling:** Pillow (`PIL`)
- **Environment Config:** `python-dotenv` (local) / Streamlit Secrets (cloud)

---

1. **Clone the repository**
   ```bash
   git clone [https://github.com/prantadasguptade/SugarDetective.git](https://github.com/prantadasguptade/SugarDetective))
   cd YOUR-REPO-NAME
