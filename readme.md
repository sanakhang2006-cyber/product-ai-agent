<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:ff4b4b,100:4b79ff&height=200&section=header&text=Blood%20Work%20Analyzer&fontSize=50&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=AI-powered%20blood%20report%20insights%20%2B%20Indian%20diet%20plans&descAlignY=60&descSize=18" alt="Blood Work Analyzer banner" />

<a href="https://github.com/sanakhang2006-cyber/blood-worker-analyzer">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=FF4B4B&center=true&vCenter=true&width=700&lines=Paste+your+blood+report+%F0%9F%A9%B8;AI+flags+the+abnormal+values+%F0%9F%94%8D;Get+a+simple+health+summary+%F0%9F%93%9D;Receive+a+practical+Indian+diet+plan+%F0%9F%A5%97" alt="Typing animation" />
</a>

<br/>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)

[![CI](https://github.com/sanakhang2006-cyber/blood-worker-analyzer/actions/workflows/ci.yml/badge.svg)](https://github.com/sanakhang2006-cyber/blood-worker-analyzer/actions/workflows/ci.yml)
![Last commit](https://img.shields.io/github/last-commit/sanakhang2006-cyber/blood-worker-analyzer?color=4b79ff)
![Stars](https://img.shields.io/github/stars/sanakhang2006-cyber/blood-worker-analyzer?style=social)

</div>

---

## ✨ What It Does

Blood reports are full of numbers that are hard to understand. **Blood Work Analyzer** turns them into plain language in seconds.

| Step | What happens |
|------|--------------|
| 🩸 **1. Paste** | Paste any blood report as text |
| 🔍 **2. Extract** | The AI reads every test and flags it as `HIGH`, `LOW` or `NORMAL` using the report's own reference ranges |
| 📝 **3. Summarize** | A short, simple-language health summary is generated |
| 🥗 **4. Advise** | A practical Indian diet plan (foods to eat more of / avoid) is suggested |

---

## 🧠 How It Works

A two-stage LLM pipeline:

```mermaid
flowchart LR
    A[📄 Blood Report] --> B[🔍 Stage 1<br/>Extract & Flag Values]
    B --> C[📝 Stage 2<br/>Health Summary + Diet Plan]
    C --> D[🖥️ Streamlit Dashboard]
```

- **Stage 1:** extracts all test values and classifies each one as HIGH / LOW / NORMAL
- **Stage 2:** takes only the flagged results and writes a health summary and an Indian diet plan using common foods like dal, sabzi, roti and chaas

<!-- Add a screenshot of your app as demo.png in the repo, then uncomment:
<div align="center">
  <img src="demo.png" alt="App screenshot" width="85%" />
</div>
-->

---

## 🚀 Quick Start

**1. Clone the repo**
```bash
git clone https://github.com/sanakhang2006-cyber/blood-worker-analyzer.git
cd blood-worker-analyzer
```

**2. Install dependencies**
```bash
python -m pip install -r requirements.txt
```

**3. Add your Gemini API key**

Create a file named `.env` in the project folder:
```env
GOOGLE_API_KEY=your_api_key_here
```
Get a free key at [Google AI Studio](https://aistudio.google.com/apikey).

> 🔒 `.env` is listed in `.gitignore`, so your key is never uploaded.

**4. Run the app**
```bash
python -m streamlit run app.py
```
Then open **http://localhost:8501** 🎉

---

## 🧪 Try It With Sample Data

Paste this into the app:

```text
Patient: Amit Verma, Age 42, Male
Date: December 15, 2026

Hemoglobin:        11.8 g/dL        (Normal: 13.5–17.5)
Total Cholesterol: 224 mg/dL        (Normal: <200)
LDL Cholesterol:   148 mg/dL        (Normal: <100)
Triglycerides:     210 mg/dL        (Normal: <150)
Glucose (Fasting): 118 mg/dL        (Normal: 70–99)
HbA1c:             6.1%             (Normal: <5.7%)
Vitamin D:         14 ng/mL         (Normal: 30–100)
Vitamin B12:       190 pg/mL        (Normal: 200–900)
```

---

## 🗂️ Project Structure

```text
blood-worker-analyzer/
├── app.py                 # Streamlit web app
├── requirements.txt       # Python dependencies
├── .gitignore             # Keeps .env out of Git
├── .github/workflows/
│   └── ci.yml             # Automated checks on every push
└── README.md
```

---

## ⚙️ Automation

Every push and pull request triggers a **GitHub Actions** workflow that:

- ✅ installs the dependencies
- ✅ checks `app.py` for syntax errors
- ✅ confirms no `.env` file was committed

The CI badge at the top of this page shows the current status.

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---------|-----|
| `No module named 'langchain_google_genai'` | Run `python -m pip install -r requirements.txt` |
| `API key required for Gemini Developer API` | Check that `.env` is in the same folder as `app.py` and has `GOOGLE_API_KEY=...` |
| `503 UNAVAILABLE` | Google's model is busy. Wait a minute and retry, or switch to `gemini-2.5-flash` |
| `streamlit` not recognized | Use `python -m streamlit run app.py` |

---

## 🗺️ Roadmap

- [ ] Upload PDF reports instead of pasting text
- [ ] Trend tracking across multiple reports
- [ ] Urdu / Hindi language output
- [ ] Downloadable summary as PDF

---

## ⚠️ Disclaimer

> This project is for **educational and informational purposes only**. It is **not** a medical device and does not provide medical advice, diagnosis or treatment. AI output can be wrong. Always consult a qualified doctor about your blood results.

---

<div align="center">

Made with ❤️ by **Sana**

⭐ If you like this project, give it a star!

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:4b79ff,100:ff4b4b&height=100&section=footer" alt="footer" />

</div>