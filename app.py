import streamlit as st
from agent import analyze_resume
import PyPDF2
import matplotlib.pyplot as plt
import re

st.set_page_config(page_title="AI Career Copilot", layout="wide")

# =========================
# 🎨 UI STYLING
# =========================
st.markdown("""
<style>
.main-title {
    font-size: 40px;
    font-weight: bold;
    color: #4CAF50;
}
.card {
    padding: 20px;
    border-radius: 12px;
    background-color: #f8f9fa;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🤖 AI Career Copilot (2026)</div>', unsafe_allow_html=True)
st.write("Smart Resume Analyzer + Job Matcher + Skill Gap AI")

# =========================
# 📂 INPUT SECTION
# =========================
col1, col2 = st.columns(2)

resume_text = ""

with col1:
    st.subheader("📄 Upload Resume (PDF)")
    uploaded_file = st.file_uploader("Upload Resume", type=["pdf"])

    if uploaded_file:
        reader = PyPDF2.PdfReader(uploaded_file)
        for page in reader.pages:
            text = page.extract_text()
            if text:
                resume_text += text
        st.success("✅ Resume Loaded")

with col2:
    st.subheader("💼 Job Description")
    job_description = st.text_area("Paste Job Description")

# =========================
# 🚀 ANALYZE BUTTON
# =========================
st.markdown("---")

if st.button("🚀 Analyze Career Fit"):

    if not resume_text:
        st.warning("Upload Resume First")
    elif not job_description:
        st.warning("Enter Job Description")
    else:
        with st.spinner("Analyzing with AI..."):
            result = analyze_resume(resume_text, job_description)

        # =========================
        # 📊 PARSE OUTPUT
        # =========================
        def extract_section(text, title):
            pattern = rf"{title}:(.*?)(\n\n|$)"
            match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
            return match.group(1).strip() if match else "Not found"

        match_score = re.search(r"(\d{1,3})%", result)
        score = int(match_score.group(1)) if match_score else 70

        missing_skills = extract_section(result, "Missing Skills")
        suggestions = extract_section(result, "Suggestions")
        roadmap = extract_section(result, "Roadmap")

        # =========================
        # 🎯 SCORE UI
        # =========================
        st.subheader("🎯 Match Score")
        st.progress(score / 100)
        st.metric("Match %", f"{score}%")

        # =========================
        # 📊 CHART (SKILL GAP)
        # =========================
        st.subheader("📊 Skill Gap Analysis")

        skills = missing_skills.split(",") if "," in missing_skills else missing_skills.split("\n")
        skills = [s.strip() for s in skills if s.strip()]

        if skills:
            values = [1] * len(skills)

            fig, ax = plt.subplots()
            ax.barh(skills, values)
            ax.set_title("Missing Skills")

            st.pyplot(fig)

        # =========================
        # 🧠 SECTIONS
        # =========================
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### ❌ Missing Skills")
            st.markdown(f'<div class="card">{missing_skills}</div>', unsafe_allow_html=True)

            st.markdown("### 💡 Suggestions")
            st.markdown(f'<div class="card">{suggestions}</div>', unsafe_allow_html=True)

        with col2:
            st.markdown("### 🛣️ Learning Roadmap")
            st.markdown(f'<div class="card">{roadmap}</div>', unsafe_allow_html=True)

        # =========================
        # 📄 RAW OUTPUT (OPTIONAL)
        # =========================
        with st.expander("🔍 Full AI Response"):
            st.write(result)