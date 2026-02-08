import streamlit as st

# ---------------- Page Configuration ----------------
st.set_page_config(
    page_title="AI Summarisation of Annual Reports",
    page_icon="📊",
    layout="centered"
)

# ---------------- Title ----------------
st.title("📊 How Can AI Summarise Annual Reports for Investors?")
st.markdown("### FinTech Classroom Demonstration App")

st.markdown("""
This application explains **how AI summarises annual reports**  
and demonstrates **real-world tools used by investors**.
""")

st.markdown("---")

# ---------------- Student Details ----------------
st.markdown("""
**Student Name:** Ayman Tebhala  
**Course:** PGPISM 2025–26  
**Roll No.:** PGPISM02004  
""")

st.markdown("---")

# ==================================================
# 1. TOPIC EXPLANATION
# ==================================================
st.header("1️⃣ Topic Explanation – What is the concept?")

st.markdown("""
AI summarisation refers to the use of artificial intelligence to read
long documents such as annual reports and generate short, meaningful summaries.

This helps investors understand company performance without reading
hundreds of pages.
""")

# ==================================================
# 2. BASIC WORKING IDEA
# ==================================================
st.header("2️⃣ Basic Working Idea – How does it work?")

st.markdown("""
• The annual report is uploaded to an AI system  
• The AI reads and understands the text  
• Important financial information is identified  
• A concise summary is generated for the investor  

This process reduces complexity and saves time.
""")

# ==================================================
# 3. FINANCIAL APPLICATION
# ==================================================
st.header("3️⃣ Financial Application – Where is this used?")

st.markdown("""
**Used by:**
• Retail investors  
• Mutual fund analysts  
• Portfolio managers  
• Wealth management platforms  

**Decisions supported:**
• Investment selection  
• Risk assessment  
• Company performance evaluation
""")

# ==================================================
# 4. REAL-LIFE EXAMPLE
# ==================================================
st.header("4️⃣ Real-Life Example")

st.markdown("""
A retail investor wants to analyse multiple companies before investing.
Instead of reading full annual reports, the investor uploads the PDF
to an AI summariser and reviews the key insights in minutes.
""")

# ==================================================
# 5. BENEFITS AND RISKS
# ==================================================
st.header("5️⃣ Benefits and Risks")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### ✅ Benefits")
    st.markdown("""
    • Saves time  
    • Improves accessibility  
    • Reduces information overload  
    • Helps retail investors  
    """)

with col2:
    st.markdown("### ⚠️ Risks")
    st.markdown("""
    • Over-reliance on AI  
    • Possible loss of context  
    • Data privacy concerns  
    """)

st.markdown("---")

# ==================================================
# LIVE DEMO GUIDE
# ==================================================
st.header("📄 Live AI PDF Summarisation – Practical Demo")

st.markdown("""
For live demonstration, please use any of the following **AI PDF summarisation tools**
commonly used in real-world finance and research.
""")

st.markdown("### 🔗 Recommended Free Tools")

st.markdown("""
🔹 [Smallpdf AI PDF Summarizer](https://smallpdf.com/pdf-summarizer)  
🔹 [ChatPDF](https://www.chatpdf.com)  
🔹 [SciSpace PDF Reader](https://scispace.com/chat-pdf)  
🔹 [PDF.ai](https://pdf.ai)  
""")

st.info("""
📌 **Demo Steps:**
1. Open any tool above  
2. Upload an annual report PDF  
3. View AI-generated summary  
4. Relate insights to investor decision-making
""")

# ---------------- Footer ----------------
st.markdown("---")
st.markdown(
    "<center><b>Made with ❤️ in India</b></center>",
    unsafe_allow_html=True
)
