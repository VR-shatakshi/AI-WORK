import streamlit as st
from database import SessionLocal, Report
from document_processor import extract_text
from ai_assistant import analyze_document

def show_verification():
    st.title("Document verification")
    uploaded = st.file_uploader("Upload a document", type=["pdf", "docx", "txt"])
    doc_type = st.selectbox("Document category", [
        "Resume / CV", "Educational certificate", "Experience certificate",
        "Identity document", "Business document", "Other"
    ])
    goal = st.text_area("What should the assistant focus on?", value="Check completeness, internal consistency, dates, names, and missing information.")
    if uploaded and st.button("Extract and analyze", type="primary"):
        try:
            text = extract_text(uploaded)
            st.session_state.active_document_text = text
            st.session_state.active_document_name = uploaded.name
            with st.spinner("AI is reviewing the document..."):
                findings = analyze_document(text, doc_type, goal)
            st.session_state.latest_findings = findings
            st.session_state.latest_doc_type = doc_type
            with SessionLocal() as db:
                db.add(Report(
                    user_id=st.session_state.user_id,
                    filename=uploaded.name,
                    document_type=doc_type,
                    extracted_text=text,
                    findings=findings
                ))
                db.commit()
            st.success("Review completed and saved to report history.")
        except Exception as exc:
            st.error(str(exc))
    if st.session_state.get("latest_findings"):
        st.subheader("AI review findings")
        st.markdown(st.session_state.latest_findings)
        st.caption("This is an AI-assisted text review, not proof of authenticity or a substitute for issuer verification.")
        st.download_button(
            "Download findings (.md)",
            data=st.session_state.latest_findings,
            file_name="document_review.md",
            mime="text/markdown"
        )
