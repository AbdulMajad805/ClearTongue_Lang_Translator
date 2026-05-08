# 🌐 LinguaFlow — Language Translator

A real-time language translation web app built with **Streamlit** using the **MyMemory Translation REST API**.

> ✅ **No API key, no signup, no credit card** — works immediately out of the box!

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io)

---

## ✨ Features

| Feature | Details |
|---|---|
| ✅ Real REST API | MyMemory Translation API (official, free) |
| 🌍 65+ Languages | Auto-detect + manual source selection |
| 🔍 Match Quality | Shows translation confidence percentage |
| 🔊 Text-to-Speech | Listen button using gTTS |
| 📋 Copy to Clipboard | One-click copy of translated text |
| ⇄ Swap Languages | Instantly swap source ↔ target |
| 🆓 Always Free | 5K chars/day free · 50K/day with email |

---

## 📊 Free Usage Limits

| Setup | Daily Limit |
|---|---|
| No configuration (default) | **5,000 characters/day** |
| Add your email to `.env` | **50,000 characters/day** |

Adding your email is optional and requires **no signup or verification** — MyMemory just uses it to track your quota.

---

## 🚀 Quick Start (VS Code)

```bash
# 1. Clone or download this project
git clone https://github.com/YOUR_USERNAME/linguaflow-translator.git
cd linguaflow-translator

# 2. Create a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Boost daily limit to 50K chars
cp .env.example .env
# Open .env and replace:  MYMEMORY_EMAIL=your_email@example.com

# 5. Run the app
streamlit run app.py
```

Opens at **http://localhost:8501** 🎉

---

## ☁️ Deploy to Streamlit Cloud (Free)

### Step 1 — Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: LinguaFlow translator"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/linguaflow-translator.git
git push -u origin main
```

> ⚠️ `.gitignore` already excludes `.env` and `secrets.toml` — your email stays private.

### Step 2 — Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io) → sign in with GitHub
2. Click **New app**
3. Select your repo · branch `main` · file `app.py`
4. *(Optional)* Click **Advanced settings → Secrets** and add:
   ```toml
   MYMEMORY_EMAIL = "your_email@example.com"
   ```
5. Click **Deploy** ✅

---

## 📁 Project Structure

```
linguaflow-translator/
├── app.py                    ← Main Streamlit application
├── requirements.txt          ← Python dependencies (4 packages)
├── .env.example              ← Optional: copy to .env, add email
├── .gitignore                ← Keeps secrets out of GitHub
├── .streamlit/
│   └── secrets.toml          ← Streamlit secrets (gitignored)
└── README.md                 ← This file
```

---

## 🛠️ Tech Stack

| Library | Purpose |
|---|---|
| [Streamlit](https://streamlit.io) | Web UI framework |
| [requests](https://docs.python-requests.org) | HTTP calls to MyMemory API |
| [gTTS](https://gtts.readthedocs.io) | Text-to-Speech audio |

