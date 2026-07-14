import streamlit as st

from summarizer import summarize
from extractors import from_pdf, from_text, from_url

st.set_page_config(
    page_title="Smart Study Notes Summarizer",
    page_icon="📚",
    layout="centered",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .block-container { max-width: 900px; padding-top: 2rem; }
    .app-title { font-size: 2.2rem; font-weight: 800; margin-bottom: 0; letter-spacing: -0.02em; }
    .app-tagline { color: #6b7280; font-size: 1rem; margin-top: 0.25rem; margin-bottom: 1.5rem; }
    .char-badge {
        display: inline-block; background: #eef2ff; color: #4338ca;
        padding: 0.2rem 0.6rem; border-radius: 999px; font-size: 0.8rem; font-weight: 600;
    }
    .stButton > button {
        width: 100%; border-radius: 10px; font-weight: 600;
        padding: 0.55rem 0; transition: all 0.2s ease-in-out;
    }
    .summary-card {
        background: #ffffff; border: 1px solid #e5e7eb; border-radius: 14px;
        padding: 1.5rem 1.75rem; margin-top: 1rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="app-title">📚 Smart Study Notes Summarizer</div>', unsafe_allow_html=True)
st.markdown('<div class="app-tagline">Turn PDFs, notes, and articles into clean, exam-ready summaries.</div>', unsafe_allow_html=True)

if "summary" not in st.session_state:
    st.session_state.summary = None
if "source" not in st.session_state:
    st.session_state.source = None

with st.sidebar:
    st.header("⚙️ Settings")
    length = st.selectbox("Summary length", ["Short", "Medium", "Detailed"], index=1)
    st.divider()
    st.subheader("How it works")
    st.markdown(
        "1. Pick an input: **PDF**, **text**, or a **URL**.\n"
        "2. Choose a summary length.\n"
        "3. Hit **Summarize** and download your notes as Markdown.\n\n"
        "Powered by an LLM — set your `OPENAI_API_KEY` in a `.env` file."
    )


def run(extract_fn, source_label):
    try:
        with st.spinner("Extracting content…"):
            text = extract_fn()
        if not text or not text.strip():
            st.warning("No text found. Try a different input.")
            return
        st.markdown(
            f'<span class="char-badge">{len(text):,} characters extracted</span>',
            unsafe_allow_html=True,
        )
        with st.spinner(f"Summarizing ({length})…"):
            summary = summarize(text, length=length)
        st.session_state.summary = summary
        st.session_state.source = source_label
    except Exception as e:
        msg = str(e)
        st.error(msg)
        if "OPENAI_API_KEY" in msg:
            st.info("Add your key to a `.env` file: `OPENAI_API_KEY=sk-...`")


tab_pdf, tab_text, tab_url = st.tabs(["📄 Upload PDF", "📝 Paste Text", "🔗 Article URL"])

with tab_pdf:
    pdf = st.file_uploader("Upload a PDF", type=["pdf"])
    if st.button("Summarize", key="btn_pdf"):
        if pdf is None:
            st.warning("Please upload a PDF first.")
        else:
            run(lambda: from_pdf(pdf.getvalue()), pdf.name)

with tab_text:
    raw = st.text_area("Paste your notes", height=240, placeholder="Paste lecture notes, an article, anything…")
    if st.button("Summarize", key="btn_text"):
        if not raw.strip():
            st.warning("Please paste some text first.")
        else:
            run(lambda: from_text(raw), "pasted-text")

with tab_url:
    url = st.text_input("Article URL", placeholder="https://example.com/article")
    if st.button("Summarize", key="btn_url"):
        if not url.strip():
            st.warning("Please enter a URL first.")
        else:
            run(lambda: from_url(url.strip()), url.strip())

if st.session_state.summary:
    st.divider()
    st.subheader("✨ Your Summary")
    st.markdown('<div class="summary-card">', unsafe_allow_html=True)
    st.markdown(st.session_state.summary)
    st.markdown("</div>", unsafe_allow_html=True)
    st.download_button(
        "⬇️ Download as Markdown",
        data=st.session_state.summary,
        file_name="summary.md",
        mime="text/markdown",
    )
