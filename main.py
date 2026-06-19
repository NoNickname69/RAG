import time
import streamlit as st

from src.rag import create_chain, ask

# Page Config

st.set_page_config(
    page_title="ResearchGPT",
    page_icon="📚",
    layout="wide",
)

# CSS

st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

</style>
""", unsafe_allow_html=True)

# Sidebar

with st.sidebar:

    st.title("📚 ResearchGPT")

    st.caption("Chat with your documents")

    st.divider()

    st.write("### 📄 Knowledge Base")
    st.write("Research Papers")

    st.divider()

    if st.button("🗑 New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Load Chain

if "chain" not in st.session_state:
    st.session_state.chain = create_chain()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Title

st.title("📚 ResearchGPT")

st.caption("Ask questions about your research papers.")

# Previous Messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input

prompt = st.chat_input("Ask anything...")

if prompt:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = ask(
                st.session_state.chain,
                prompt
            )

            answer = response["answer"]

            # Typing Animation

            placeholder = st.empty()

            text = ""

            for word in answer.split():

                text += word + " "

                placeholder.markdown(text + "▌")

                time.sleep(0.02)

            placeholder.markdown(text)

            # Sources

            if "context" in response:

                with st.expander("📚 Sources"):

                    shown = set()

                    for doc in response["context"]:

                        source = doc.metadata.get(
                            "source",
                            "Unknown"
                        )

                        page = doc.metadata.get(
                            "page",
                            "?"
                        )

                        key = (source, page)

                        if key not in shown:

                            shown.add(key)

                            st.write(f"📄 **{source}**")
                            st.write(f"Page {page}")
                            st.divider()

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
    )