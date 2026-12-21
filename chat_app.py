import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent

load_dotenv()

st.set_page_config(page_title="Product Query Agent", page_icon="🛒", layout="centered")

# ------------------------------------------------------------------ data
PRODUCTS = {
    "wireless headphones": {"price": 79.99, "rating": 4.6, "description": "Over-ear Bluetooth, 30-hr battery, active noise cancellation."},
    "smart watch": {"price": 199.99, "rating": 4.3, "description": "Tracks heart rate and sleep. 5-day battery, water-resistant."},
    "mechanical keyboard": {"price": 129.00, "rating": 4.8, "description": "Tenkeyless, Cherry MX Brown switches, per-key RGB."},
    "laptop stand": {"price": 34.99, "rating": 4.5, "description": "Adjustable aluminium, fits 11-17 inch laptops, folds flat."},
}
REVIEWS = {
    "wireless headphones": {"reviews": 1262, "rating": 4.6},
    "smart watch": {"reviews": 340, "rating": 3.9},
    "mechanical keyboard": {"reviews": 67, "rating": 4.8},
    "laptop stand": {"reviews": 781, "rating": 4.5},
}


@tool
def get_product(name: str) -> str:
    """Look up a product by name and return its price, rating and description."""
    p = PRODUCTS.get(name.lower())
    return str(p) if p else f"Product not found. Available: {', '.join(PRODUCTS)}"


@tool
def get_review(name: str) -> str:
    """Look up a product by name and return its number of reviews and rating."""
    r = REVIEWS.get(name.lower())
    return str(r) if r else "Review not available for this product"


@st.cache_resource
def load_agent():
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
    return create_agent(
        llm,
        tools=[get_product, get_review],
        system_prompt=(
            "You are a helpful product assistant for an online tech store. "
            "Only answer questions about the store's products. "
            "If a product isn't found, say so. Never invent prices, stock or reviews."
        ),
    )


# ------------------------------------------------------------------ style
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Figtree:wght@400;500;600&display=swap');

html, body, .stApp, [class*="css"] { font-family: 'Figtree', sans-serif; }
.stApp { background: #EEF2F8; }
#MainMenu, footer, header[data-testid="stHeader"] { visibility: hidden; height: 0; }
.block-container { padding-top: 1.6rem; max-width: 760px; }

/* hero: the one animated showpiece */
.hero {
  background: linear-gradient(120deg, #3355FF, #6A3DF0, #00A6C7, #3355FF);
  background-size: 300% 300%;
  animation: drift 14s ease infinite;
  border-radius: 22px;
  padding: 2rem 2rem 1.8rem 2rem;
  margin-bottom: 1.4rem;
  color: #fff;
}
.hero h1 {
  font-family: 'Bricolage Grotesque', sans-serif;
  font-weight: 800; font-size: 2.3rem; line-height: 1.1;
  margin: 0 0 .5rem 0; color: #fff; padding: 0;
}
.hero p { margin: 0; font-size: 1.05rem; opacity: .92; max-width: 34rem; }
@keyframes drift { 0% {background-position: 0% 50%} 50% {background-position: 100% 50%} 100% {background-position: 0% 50%} }

/* chat bubbles */
[data-testid="stChatMessage"] {
  background: #fff; border: 1px solid #DCE3F0; border-radius: 16px;
  padding: .9rem 1.1rem; margin-bottom: .6rem;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) { background: #101B3D; border-color: #101B3D; }
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) * { color: #fff; }

/* suggestion chips and buttons */
.stButton > button {
  border-radius: 999px; border: 1.5px solid #3355FF; background: #fff; color: #3355FF;
  font-weight: 600; padding: .45rem 1rem; transition: background .15s, color .15s, transform .15s;
}
.stButton > button:hover { background: #3355FF; color: #fff; border-color: #3355FF; transform: translateY(-1px); }
.stButton > button:focus-visible { outline: 3px solid #FFD24A; outline-offset: 2px; }

/* thinking indicator */
.dots span {
  display: inline-block; width: 9px; height: 9px; margin-right: 6px; border-radius: 50%;
  background: #3355FF; animation: hop 1.2s infinite ease-in-out;
}
.dots span:nth-child(2) { animation-delay: .15s; }
.dots span:nth-child(3) { animation-delay: .3s; }
@keyframes hop { 0%, 80%, 100% {transform: translateY(0); opacity: .35} 40% {transform: translateY(-7px); opacity: 1} }

/* tool badges under answers */
.badge {
  display: inline-block; background: #E6EBFF; color: #2A3FB5; border-radius: 999px;
  font-size: .78rem; font-weight: 600; padding: .15rem .65rem; margin: .3rem .35rem 0 0;
}

/* sidebar price tags */
[data-testid="stSidebar"] { background: #101B3D; }
[data-testid="stSidebar"] h3, [data-testid="stSidebar"] p, [data-testid="stSidebar"] span { color: #fff; }
.side-title { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 1.35rem; color: #fff; margin-bottom: .2rem; }
.side-sub { color: #AEB8D8; font-size: .9rem; margin-bottom: 1rem; }
.tag {
  background: #FFD24A; color: #101B3D; border-radius: 4px 14px 14px 4px;
  padding: .55rem .9rem; margin-bottom: .55rem; display: flex; justify-content: space-between; align-items: center;
  font-weight: 600; position: relative;
}
.tag small { font-weight: 500; opacity: .75; display: block; }
.tag b { font-family: 'Bricolage Grotesque', sans-serif; font-size: 1.15rem; }

@media (prefers-reduced-motion: reduce) {
  .hero, .dots span { animation: none; }
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

DOTS = '<div class="dots"><span></span><span></span><span></span></div>'
TOOL_LABELS = {"get_product": "Product details", "get_review": "Reviews"}
SUGGESTIONS = [
    "What is the price and reviews of smart watch?",
    "I have $100, what can I buy?",
    "Which product has the best rating?",
    "Compare wireless headphones and laptop stand",
]

# ------------------------------------------------------------------ sidebar
with st.sidebar:
    st.markdown('<div class="side-title">In the store</div><div class="side-sub">Ask about any of these.</div>', unsafe_allow_html=True)
    for name, p in PRODUCTS.items():
        st.markdown(
            f'<div class="tag"><span>{name.title()}<small>★ {p["rating"]}</small></span><b>${p["price"]:.2f}</b></div>',
            unsafe_allow_html=True,
        )
    st.write("")
    if st.button("Clear chat", use_container_width=True):
        st.session_state.chat = []
        st.rerun()

# ------------------------------------------------------------------ page
st.markdown(
    '<div class="hero"><h1>🛒 Product Query Agent</h1>'
    "<p>Prices, ratings and reviews for our tech range, answered in seconds.</p></div>",
    unsafe_allow_html=True,
)

agent = load_agent()

if "chat" not in st.session_state:
    st.session_state.chat = []

question = st.session_state.pop("pending", None)

for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("tools"):
            st.markdown("".join(f'<span class="badge">{TOOL_LABELS.get(t, t)}</span>' for t in msg["tools"]), unsafe_allow_html=True)

if not st.session_state.chat and not question:
    st.markdown("**Try asking:**")
    cols = st.columns(2)
    for i, s in enumerate(SUGGESTIONS):
        if cols[i % 2].button(s, key=f"chip{i}", use_container_width=True):
            st.session_state.pending = s
            st.rerun()

typed = st.chat_input("Ask about a product...")
question = question or typed

if question:
    st.session_state.chat.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        slot = st.empty()
        slot.markdown(DOTS, unsafe_allow_html=True)
        try:
            history = [{"role": m["role"], "content": m["content"]} for m in st.session_state.chat]
            result = agent.invoke({"messages": history})

            content = result["messages"][-1].content
            if isinstance(content, list):
                content = "".join(p.get("text", "") if isinstance(p, dict) else str(p) for p in content)

            tools = []
            for m in result["messages"]:
                for call in getattr(m, "tool_calls", None) or []:
                    tools.append(call["name"])
            tools = list(dict.fromkeys(tools))

            slot.empty()
            st.markdown(content)
            if tools:
                st.markdown("".join(f'<span class="badge">{TOOL_LABELS.get(t, t)}</span>' for t in tools), unsafe_allow_html=True)
            st.session_state.chat.append({"role": "assistant", "content": content, "tools": tools})
        except Exception as e:
            slot.empty()
            st.session_state.chat.pop()
            st.error(f"Couldn't get an answer. Check your GROQ_API_KEY, or wait a minute and try again.\n\n{str(e)[:200]}")