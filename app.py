# ── IMPORTS ──────────────────────────────────────
import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# ── LOAD YOUR API KEY ─────────────────────────────
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

# ── PAGE SETUP ────────────────────────────────────
st.set_page_config(
    page_title="AI Bug Report Generator",
    page_icon="🐛",
    layout="centered"
)

# ── HEADING ───────────────────────────────────────
st.title("🐛 AI Bug Report Generator")
st.markdown("Paste your rough bug notes → get a perfect JIRA-ready report")
st.divider()

# ── INPUT AREA ────────────────────────────────────
raw_notes = st.text_area(
    label="📝 Paste your raw bug notes here",
    placeholder="Example: game crashes when i click shop button on android low end phone, happened 3 times, build 2.4.1",
    height=160
)

# ── DROPDOWNS ─────────────────────────────────────
col1, col2 = st.columns(2)
with col1:
    platform = st.selectbox("Platform", ["Android", "iOS", "Both", "PC"])
with col2:
    severity = st.selectbox("Severity", ["Critical", "High", "Medium", "Low"])

# ── THE BUTTON ────────────────────────────────────
if st.button("✨ Generate Bug Report", type="primary"):

    if not raw_notes.strip():
        st.warning("Please paste some bug notes first!")
    else:
        with st.spinner("AI is writing your bug report..."):

            # ── THE PROMPT ────────────────────────────────
            prompt = f"""You are a senior Game QA Engineer.
Convert these rough bug notes into a professional JIRA bug report.

Raw notes: {raw_notes}
Platform: {platform}
Severity: {severity}

Write the report in EXACTLY this format:

**TITLE:** [Short, clear bug title under 10 words]

**ENVIRONMENT:**
- Platform: {platform}
- Severity: {severity}
- Build: [extract from notes or write Not specified]

**STEPS TO REPRODUCE:**
1. [Step 1]
2. [Step 2]
3. [Continue as needed]

**EXPECTED RESULT:**
[What should happen]

**ACTUAL RESULT:**
[What actually happened]

**IMPACT:**
[How this affects the player experience]

**SUGGESTED LABELS:** [3-5 JIRA labels like: crash, shop, android, regression]
"""

            # ── CALL GEMINI ───────────────────────────────
            try:
                response = model.generate_content(prompt)
                result = response.text

                # ── SHOW THE RESULT ───────────────────────
                st.success("✅ Bug report generated!")
                st.divider()
                st.markdown(result)

                # ── DOWNLOAD BUTTON ───────────────────────
                st.download_button(
                    label="📋 Download as .txt",
                    data=result,
                    file_name="bug_report.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")