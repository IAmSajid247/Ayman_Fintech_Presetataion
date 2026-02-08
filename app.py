import streamlit as st
import numpy as np

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="When AI Goes Wrong in Finance",
    page_icon="⚠️",
    layout="wide"
)

# -----------------------------
# TITLE
# -----------------------------
st.title("⚠️ When AI Goes Wrong: Financial Losses Due to Wrong Predictions")
st.subheader("An Interactive FinTech Demonstration using Simple AI Logic")

st.markdown("""
This application explains **how incorrect AI / ML predictions can directly lead to financial losses**  
in **banking (credit risk)** and **financial markets (trading decisions)**.
""")

st.divider()

# ======================================================
# 1. TOPIC EXPLANATION
# ======================================================
st.header("1️⃣ Topic Explanation – What is the Concept?")

st.markdown("""
**Artificial Intelligence (AI)** and **Machine Learning (ML)** are widely used in finance to  
**predict future outcomes** and **support money-related decisions**.

Common predictions include:
- Will a borrower repay a loan?
- Will a stock price go up or down?
- Is a transaction fraudulent?

These predictions **directly affect financial decisions** involving large sums of money.

🔴 **If the prediction is wrong, the financial decision based on it can cause losses.**
""")

st.info("Key Idea: Wrong Prediction ➜ Wrong Decision ➜ Financial Loss")

# ======================================================
# 2. BASIC WORKING IDEA (NON-TECHNICAL)
# ======================================================
st.header("2️⃣ Basic Working Idea – How Does the System Work?")

st.markdown("""
In simple terms, an AI system works like this:

1. It studies **past data**
2. It identifies **patterns**
3. It applies these patterns to **new cases**
4. It gives a **prediction**
5. Humans or automated systems **act on that prediction**

⚠️ AI does **not understand reality** — it only understands **data patterns**.
If the data or assumptions are wrong, predictions can be incorrect.
""")

st.success("AI supports decisions, but it does not guarantee correctness.")

# ======================================================
# 3. FINANCIAL APPLICATION
# ======================================================
st.header("3️⃣ Financial Applications of AI in Finance")

use_case = st.selectbox(
    "Select a financial area where AI is used:",
    ["Credit Risk (Banking)", "Trading & Investment"]
)

if use_case == "Credit Risk (Banking)":
    st.markdown("""
    **Used by:** Banks, NBFCs, FinTech lenders  
    **Decision supported:** Loan approval or rejection  

    AI predicts whether a borrower will **repay or default**.
    """)
else:
    st.markdown("""
    **Used by:** Traders, hedge funds, algorithmic trading desks  
    **Decision supported:** Buy / Sell / Hold decisions  

    AI predicts **future price movement** of assets.
    """)

# ======================================================
# 4. REAL-LIFE INTERACTIVE DEMOS
# ======================================================
st.header("4️⃣ Real-Life Interactive Demonstrations")

tab1, tab2 = st.tabs(["🏦 Credit Risk Demo", "📈 Trading Prediction Demo"])

# -----------------------------
# CREDIT RISK DEMO
# -----------------------------
with tab1:
    st.subheader("🏦 Credit Risk: Wrong Loan Approval")

    loan_amount = st.slider("Loan Amount (₹)", 100000, 1000000, 500000, step=50000)
    ai_probability = st.slider("AI Predicted Probability of Repayment (%)", 0, 100, 70)

    threshold = 60

    if ai_probability >= threshold:
        st.success("✅ Loan Approved by AI")
        outcome = st.radio(
            "Actual Borrower Outcome:",
            ["Repaid Loan", "Defaulted on Loan"]
        )

        if outcome == "Defaulted on Loan":
            st.error(f"❌ Financial Loss to Bank: ₹{loan_amount:,}")
        else:
            st.success("✔️ No Loss – AI prediction was correct")
    else:
        st.warning("❌ Loan Rejected by AI – No Exposure")

# -----------------------------
# TRADING DEMO
# -----------------------------
with tab2:
    st.subheader("📈 Trading: Wrong Buy/Sell Signal")

    investment = st.slider("Investment Amount (₹)", 10000, 500000, 100000, step=10000)
    ai_signal = st.selectbox("AI Trading Signal", ["Buy", "Sell"])
    actual_movement = st.selectbox("Actual Market Movement", ["Price Went Up", "Price Went Down"])

    loss_percentage = 0.10

    if ai_signal == "Buy" and actual_movement == "Price Went Down":
        loss = int(investment * loss_percentage)
        st.error(f"❌ Wrong Buy Signal → Loss of ₹{loss:,}")
    elif ai_signal == "Sell" and actual_movement == "Price Went Up":
        loss = int(investment * loss_percentage)
        st.error(f"❌ Wrong Sell Signal → Missed Gain of ₹{loss:,}")
    else:
        st.success("✔️ AI Prediction Correct – No Loss")

# ======================================================
# 5. BENEFITS AND RISKS
# ======================================================
st.header("5️⃣ Benefits and Risks of Using AI in Finance")

col1, col2 = st.columns(2)

with col1:
    st.subheader("✅ Benefits")
    st.markdown("""
    - Faster decision-making  
    - Handles large volumes of data  
    - Reduces human bias  
    - Scalable and cost-efficient  
    """)

with col2:
    st.subheader("⚠️ Risks")
    st.markdown("""
    - Wrong predictions cause financial losses  
    - Over-reliance on automation  
    - Poor data leads to poor decisions  
    - Models fail in unusual situations  
    - Lack of transparency (black-box models)  
    """)

st.divider()

# ======================================================
# FINAL TAKEAWAY
# ======================================================
st.success("""
**Final Takeaway:**  
AI is a powerful decision-support tool in finance,  
but incorrect predictions can directly lead to **monetary losses**.

➡️ Human oversight and risk controls are essential.
""")

# ======================================================
# FOOTER
# ======================================================
st.markdown("""
<hr>
<div style="text-align:center; font-size:14px;">
<b>Student Name:</b> Sajid Bagwan<br>
<b>Course:</b> PGPISM 2025–26<br>
<b>Roll No.:</b> PGPISM02038<br><br>
Made with ❤️ in India
</div>
""", unsafe_allow_html=True)
