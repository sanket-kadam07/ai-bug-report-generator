# 🐛 AI Bug Report Generator

> Paste messy bug notes → get a perfect, JIRA-ready bug report in seconds.

Built by a **Senior Game QA Engineer** who got tired of spending 10 minutes formatting bug reports that should take 10 seconds. This tool uses Google Gemini AI to instantly convert rough tester notes into structured, professional defect reports.

---

## 📸 What It Does

**Input — what you type:**
```
game crashes when clicking shop button on samsung galaxy a12, 
happens every time, build 2.4.1, player loses cart items
```

**Output — what you get:**

```
TITLE: Game Crashes on Shop Button Tap — Android Low-End Devices

ENVIRONMENT:
- Platform: Android
- Severity: Critical
- Build: 2.4.1

STEPS TO REPRODUCE:
1. Launch the game on a low-end Android device (e.g. Samsung Galaxy A12)
2. Navigate to the Shop screen
3. Tap the Shop button

EXPECTED RESULT:
Shop screen opens and displays available items without interruption.

ACTUAL RESULT:
Game crashes immediately. Player's cart items are lost and not recovered on relaunch.

IMPACT:
Players are unable to access the shop. Cart data loss creates a poor player experience
and may trigger support tickets and refund requests.

SUGGESTED LABELS: crash, shop, android, low-end-device, regression
```

---

## 🚀 Features

- ✅ Converts raw notes into structured JIRA bug reports instantly
- ✅ Selectable platform (Android / iOS / Both / PC)
- ✅ Selectable severity (Critical / High / Medium / Low)
- ✅ Download report as `.txt` file
- ✅ Powered by Google Gemini AI (free tier)
- ✅ Runs locally — your data never leaves your machine

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Streamlit | Web interface |
| Google Gemini API | AI report generation |
| python-dotenv | Secure API key management |

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.8 or higher
- A free Google Gemini API key from [aistudio.google.com](https://aistudio.google.com)

### 1. Clone the repository
```bash
git clone https://github.com/YOUR-USERNAME/ai-bug-report-generator.git
cd ai-bug-report-generator
```

### 2. Install dependencies
```bash
pip install streamlit google-generativeai python-dotenv
```

### 3. Set up your API key
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your-gemini-api-key-here
```

### 4. Run the app
```bash
# Windows
python -m streamlit run app.py

# Mac / Linux
streamlit run app.py
```

### 5. Open in browser
Your app will open automatically at `http://localhost:8501`

---

## 🎮 Built For Game QA

This tool was built specifically with **mobile game testing** in mind:

- Handles LiveOps event bugs, IAP issues, and crash reports
- Understands platform-specific context (Android low-end vs high-end, iOS versions)
- Outputs labels relevant to game testing workflows
- Prompt engineered by a QA engineer — not a generic template

---

## 📁 Project Structure

```
ai-bug-report-generator/
│
├── app.py              # Main Streamlit application
├── .env                # Your API key (never committed to GitHub)
├── .gitignore          # Keeps .env out of version control
└── README.md           # You are here
```

---

## 🔒 Security

- API key is stored in `.env` and excluded from version control via `.gitignore`
- No data is stored or logged — every request is stateless
- Never commit your `.env` file to GitHub

---

## 🗺️ Part of My AI for QA Portfolio

This is **Project 1 of 5** in my AI tools for Game QA series:

| # | Project | Status |
|---|---------|--------|
| 1 | 🐛 AI Bug Report Generator | ✅ Complete |
| 2 | 📋 Game Test Case Generator | 🔜 Coming soon |
| 3 | ⚙️ LiveOps Config Validator | 🔜 Coming soon |
| 4 | 💬 Player Sentiment Analyser | 🔜 Coming soon |
| 5 | 🤖 AI QA Copilot Dashboard | 🔜 Coming soon |

---

## 👤 About Me

**Sanket Kadam** — Senior Game QA Engineer with 3+ years in mobile game testing and LiveOps validation.

- 🔗 [LinkedIn](https://linkedin.com/in/sanketkadam)
- 📧 sanketkadam1439@gmail.com

---

## 📄 License

MIT License — free to use, modify, and share.