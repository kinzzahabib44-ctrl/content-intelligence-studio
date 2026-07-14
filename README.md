# 🔮 Content Intelligence Studio

> A modern AI-powered document analysis app — upload any file or URL and get instant summaries, insights, sentiment, and more. Built with **Streamlit** and **Google Gemini 2.0**.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red?style=flat-square&logo=streamlit)
![Gemini](https://img.shields.io/badge/Gemini-2.0_Flash-purple?style=flat-square&logo=google)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## ✨ Features

| Feature | Details |
|---|---|
| 📄 **Multi-format input** | PDF, DOCX, TXT files + web URLs + YouTube transcripts |
| 🤖 **AI Analysis** | Executive Summary, Key Takeaways, Actionable Insights, Themes, Sentiment, Tone, Tags |
| 🎨 **Premium UI** | Clean light theme, glassmorphism cards, smooth animations |
| 🔀 **Comparison mode** | Analyse two documents side-by-side |
| ⬇️ **Export** | Download full analysis as Markdown report |
| 🕑 **History** | Last 50 analyses saved locally |

---

## 🚀 Quick Setup

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/content-intelligence-studio.git
cd content-intelligence-studio
```

### 2. Create virtual environment
```bash
python -m venv .venv

# Windows:
.venv\Scripts\activate

# Mac / Linux:
source .venv/bin/activate
```

### 3. Install dependencies
```bash
python -m pip install -r requirements.txt
```

### 4. Get a free Gemini API key
Go to → **https://aistudio.google.com** → click **"Get API key"**

> ⚠️ **Pakistan / restricted region users:** Google Gemini API may require a VPN. Use any free VPN and connect to US/EU before running the app.

### 5. Add your API key
Open `.env` and paste your key:
```
GOOGLE_API_KEY=AIzaSy...your_key_here
```

### 6. Run
```bash
python -m streamlit run app.py
```

App opens at **http://localhost:8501** 🎉

---

## 📁 Project Structure

```
content-intelligence-studio/
├── app.py                   # Main Streamlit application
├── utils/
│   ├── __init__.py
│   ├── styles.py            # Premium light-theme CSS
│   ├── extractors.py        # PDF / DOCX / TXT / URL / YouTube text extraction
│   ├── ai_processor.py      # Google Gemini API integration
│   └── file_handler.py      # Local history (JSON persistence)
├── .env                     # ← your API key goes here (not committed)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ☁️ Deploy Free on Streamlit Cloud

1. Push this repo to GitHub
2. Go to **https://streamlit.io/cloud** → "New app" → select your repo
3. Under **Secrets**, add:
   ```toml
   GOOGLE_API_KEY = "AIzaSy...your_key_here"
   ```
4. Click **Deploy** — you get a public URL in ~60 seconds

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| UI | Streamlit + custom CSS |
| LLM | Google Gemini 2.0 Flash (`google-genai`) |
| PDF parsing | PyPDF2 |
| DOCX parsing | python-docx |
| Web scraping | requests + BeautifulSoup4 |
| YouTube | youtube-transcript-api |
| Storage | Local JSON (no DB needed) |

---

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit changes: `git commit -m "Add your feature"`
4. Push: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

MIT — free to use, modify, and deploy.
