"""Streamlit chat interface for the sample shop FAQ bot."""
import streamlit as st

from faq_bot.matcher import FAQMatcher

st.set_page_config(page_title="Shop FAQ Assistant", page_icon="🛍️")
st.title("🛍️ Shop FAQ Assistant")
st.caption("Ask about orders, shipping, returns, payments, and more.")

FALLBACK = "Sorry, I didn't understand that. Could you rephrase?"

@st.cache_resource
def load_matcher() -> FAQMatcher:
    return FAQMatcher()

try:
    matcher = load_matcher()
except LookupError:
    st.error(
        "NLTK language data is missing. In your project environment run: "
        "python -m nltk.downloader stopwords wordnet omw-1.4"
    )
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What would you like to know?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    answer, score = matcher.answer(prompt)
    response = answer or FALLBACK
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)
        if answer:
            st.caption(f"Match confidence: {score:.0%}")

if st.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()
