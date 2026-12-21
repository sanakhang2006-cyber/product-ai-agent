<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:3355FF,100:00A6C7&height=200&section=header&text=Product%20Query%20Agent&fontSize=50&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=A%20tool-calling%20AI%20agent%20for%20an%20online%20tech%20store&descAlignY=60&descSize=18" alt="Product Query Agent banner" />

<a href="https://github.com/sanakhang2006-cyber/product-query-agent">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=3355FF&center=true&vCenter=true&width=720&lines=Ask+about+any+product+%F0%9F%9B%92;The+agent+picks+the+right+tool+%F0%9F%A7%A0;Chains+product+and+review+lookups+%F0%9F%94%97;Never+invents+prices+or+reviews+%E2%9C%85" alt="Typing animation" />
</a>

<br/>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036?style=for-the-badge&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

[![CI](https://github.com/sanakhang2006-cyber/product-query-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/sanakhang2006-cyber/product-query-agent/actions/workflows/ci.yml)
![Last commit](https://img.shields.io/github/last-commit/sanakhang2006-cyber/product-query-agent?color=3355FF)
![Stars](https://img.shields.io/github/stars/sanakhang2006-cyber/product-query-agent?style=social)

</div>

---

## ✨ What It Does

A shopping assistant that answers questions about a small tech catalog. It does not guess. It **looks the answer up with tools** and then explains it in plain language.

| You ask | The agent does |
|---------|----------------|
| *"What is the price of wireless headphones?"* | Calls the **product** tool |
| *"How do people like the smart watch?"* | Calls the **review** tool |
| *"Price and reviews of smart watch"* | Calls **both** tools and combines the results |
| *"I have $100, what can I buy?"* | Looks up products, then reasons about the budget |
| *"Price of gaming mouse"* | Says the product isn't available instead of making one up |

---

## 🧠 How It Works

This is a **single tool-calling agent** (ReAct-style loop) built with LangChain's `create_agent`, which runs on LangGraph.

```mermaid
flowchart TD
    A[💬 User question] --> B{🧠 LLM decides}
    B -->|needs price or details| C[🔧 get_product]
    B -->|needs reviews| D[🔧 get_review]
    C --> B
    D --> B
    B -->|has enough info| E[✅ Final answer]
```

The model keeps looping between thinking and tool calls until it has what it needs, then writes the answer.

### 🧰 Tools

| Tool | Returns |
|------|---------|
| `get_product(name)` | Price, rating and description |
| `get_review(name)` | Number of reviews and rating |

---

## 🧱 Tech Stack

| Layer | Technology |
|-------|-----------|
| LLM | `openai/gpt-oss-120b` |
| Inference | Groq (`langchain-groq`) |
| Agent framework | LangChain `create_agent` on LangGraph |
| Tools | `@tool` decorated Python functions |
| Interface | Streamlit chat UI with custom CSS and animations |
| Config | `python-dotenv` |

<!-- Add a screenshot of the chat UI as demo.png in the repo, then uncomment:
<div align="center">
  <img src="demo.png" alt="App screenshot" width="85%" />
</div>
-->

---

## 🚀 Quick Start

**1. Clone the repo**
```bash
git clone https://github.com/sanakhang2006-cyber/product-query-agent.git
cd product-query-agent
```

**2. Install dependencies**
```bash
python -m pip install -r requirements.txt
```

**3. Add your Groq API key**

Create a file named `.env` in the project folder:
```env
GROQ_API_KEY=your_groq_key_here
```
Get a free key at [console.groq.com/keys](https://console.groq.com/keys).

> 🔒 `.env` is listed in `.gitignore`, so your key is never uploaded.

**4. Run it**

Chat interface:
```bash
python -m streamlit run chat_app.py
```
Then open **http://localhost:8501** 🎉

Or explore step by step in the notebook: open `product_query_agent.ipynb`, select your Python kernel and run the cells in order.

---

## 💬 Questions To Try

```text
what is the price and reviews of smart watch
I have $100, what can I buy
which product has the best rating
is the mechanical keyboard reliable? it has only 67 reviews
price of gaming mouse
```

The keyboard question is a good test: it has a 4.8 rating but only 67 reviews, so a good answer points out the small sample size.

---

## 🗂️ Project Structure

```text
product-query-agent/
├── chat_app.py                 # Streamlit chat UI (animated)
├── product_query_agent.ipynb   # Step-by-step notebook version
├── requirements.txt            # Python dependencies
├── .gitignore                  # Keeps .env out of Git
├── .github/workflows/
│   └── ci.yml                  # Automated checks on every push
└── README.md
```

---

## ⚙️ Automation

Every push and pull request triggers a **GitHub Actions** workflow that:

- ✅ installs the dependencies
- ✅ checks `chat_app.py` for syntax errors
- ✅ confirms no `.env` file was committed

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---------|-----|
| `model_not_found` (404) | Groq retires models over time. Change the model name in `chat_app.py` and the notebook to a current one from [Groq's model list](https://console.groq.com/docs/models) |
| `GROQ_API_KEY` not set | Check that `.env` is in the same folder and has `GROQ_API_KEY=...` with no quotes |
| `No module named 'langchain_groq'` | Run `python -m pip install -r requirements.txt` and select the same Python as the notebook kernel |
| `cannot import name 'create_agent'` | Upgrade with `python -m pip install -U langchain langchain-groq` |
| `streamlit` not recognized | Use `python -m streamlit run chat_app.py` |

---

## 🗺️ Roadmap

- [ ] Replace the Python dictionaries with a real database or API
- [ ] Add a stock-check tool
- [ ] Add RAG over product documents
- [ ] Persistent memory across sessions
- [ ] Multi-agent version (products, orders, support)

---

<div align="center">

Made with ❤️ by **Sana**

⭐ If you like this project, give it a star!

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00A6C7,100:3355FF&height=100&section=footer" alt="footer" />

</div>