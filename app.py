
import streamlit as st
from reviewer import review_code

# Page configuration
st.set_page_config(
    page_title="AI Code Reviewer",
    page_icon="🤖",
    layout="wide"
)

# Main heading
st.title("🤖 AI Code Reviewer")

st.write(
    "Analyze your code, find potential bugs "
    "and improve your programming skills with AI."
)

st.divider()

# Sidebar settings
st.sidebar.title("⚙️ Settings")

language = st.sidebar.selectbox(
    "Select Programming Language",
    ["Python", "Java", "JavaScript"]
)

st.sidebar.info("Powered by Gemini AI")

# Code input section
st.subheader("💻 Enter Your Code")

code = st.text_area(
    "Paste your source code here:",
    height=300,
    placeholder="Write or paste your code here..."
)

# Review button
if st.button("🔍 Review My Code", type="primary"):

    if not code.strip():
        st.warning("Please enter some code first.")

    elif len(code) > 20000:
        st.warning("Please submit code under 20,000 characters.")

    else:
        try:
            with st.spinner("AI is reviewing your code..."):

                result = review_code(language, code)

            if not result:
                st.error("Gemini returned an empty response.")

            else:
                st.success("Code review completed!")

                st.subheader("📋 AI Review Report")

                st.markdown(result)

                st.download_button(
                    label="📥 Download Review Report",
                    data=result,
                    file_name="code_review.txt",
                    mime="text/plain"
                )

        except Exception as e:
            st.error(f"Something went wrong: {str(e)}")

st.divider()

st.caption("AI Code Reviewer | Built with Python and Gemini")
