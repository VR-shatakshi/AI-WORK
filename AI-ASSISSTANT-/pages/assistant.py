import streamlit as st
from ai_assistant import answer_question

def show_assistant():
    st.title("Ask the document assistant")
    text = st.session_state.get("active_document_text")
    if not text:
        st.info("Upload and analyze a document first in the Verify document section.")
        return
    st.caption(f"Current document: {st.session_state.get('active_document_name', 'Uploaded document')}")
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []
    for message in st.session_state.chat_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    question = st.chat_input("Ask something about your document...")
    if question:
        st.session_state.chat_messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        try:
            with st.spinner("Thinking..."):
                answer = answer_question(text, question, st.session_state.chat_messages[:-1])
            st.session_state.chat_messages.append({"role": "assistant", "content": answer})
            with st.chat_message("assistant"):
                st.markdown(answer)
        except Exception as exc:
            st.error(str(exc))
