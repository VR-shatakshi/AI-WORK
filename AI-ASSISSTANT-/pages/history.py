import streamlit as st
from database import get_user_reports

def show_history():
    st.title("Report history")
    reports = get_user_reports(st.session_state.user_id)
    if not reports:
        st.info("No reports yet. Analyze a document to create your first report.")
        return
    for report in reports:
        label = f"{report.filename} — {report.created_at.strftime('%d %b %Y, %I:%M %p')}"
        with st.expander(label):
            st.caption(f"Category: {report.document_type}")
            st.markdown(report.findings)
            st.download_button(
                "Download this report",
                data=report.findings,
                file_name=f"review_{report.id}.md",
                mime="text/markdown",
                key=f"download_{report.id}"
            )
