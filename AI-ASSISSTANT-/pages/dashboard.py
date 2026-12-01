import streamlit as st
from database import get_user_reports

def show_dashboard():
    st.title("Dashboard")
    st.write("Welcome to your AI-powered document review workspace.")
    reports = get_user_reports(st.session_state.user_id)
    a, b = st.columns(2)
    a.metric("Reports created", len(reports))
    b.metric("Latest review", reports[0].created_at.strftime("%d %b %Y") if reports else "—")
    st.subheader("Get started")
    st.markdown("- Open **Verify document** to upload a PDF, DOCX, or TXT file.\n- Review the AI findings and save a report.\n- Open **Ask AI** to ask questions about the currently loaded document.\n- Use **Report history** to revisit earlier reviews.")
    st.info("AI findings are decision-support only. Confirm important details with the issuing organization.")


# import streamlit as st
# from database import get_user_reports


# def show_dashboard():

#     # ---------------- CUSTOM DASHBOARD CSS ----------------

#     st.markdown("""
#     <style>

#     .dashboard-hero {
#         background: linear-gradient(
#             120deg,
#             rgba(15, 35, 75, 0.95),
#             rgba(20, 60, 125, 0.75),
#             rgba(10, 20, 45, 0.95)
#         );
#         border: 1px solid rgba(59,130,246,0.35);
#         border-radius: 20px;
#         padding: 35px;
#         margin-bottom: 30px;
#         box-shadow: 0 10px 35px rgba(0,0,0,0.25);
#         animation: fadeIn 0.8s ease;
#     }

#     .dashboard-hero h1 {
#         color: #ffffff;
#         font-size: 34px;
#         font-weight: 800;
#         margin-bottom: 10px;
#     }

#     .dashboard-hero p {
#         color: #bfdbfe;
#         font-size: 16px;
#         margin-bottom: 0;
#     }

#     .hero-tag {
#         display: inline-block;
#         background: rgba(59,130,246,0.2);
#         color: #93c5fd;
#         padding: 7px 14px;
#         border-radius: 20px;
#         font-size: 12px;
#         margin-bottom: 15px;
#         border: 1px solid rgba(96,165,250,0.3);
#     }

#     .section-heading {
#         color: #f1f5f9;
#         font-size: 22px;
#         font-weight: 700;
#         margin: 28px 0 18px 0;
#     }

#     .feature-card {
#         background: linear-gradient(
#             145deg,
#             rgba(25,40,68,0.95),
#             rgba(13,20,36,0.95)
#         );
#         border: 1px solid #263c60;
#         border-radius: 16px;
#         padding: 23px;
#         min-height: 175px;
#         transition: all 0.3s ease;
#     }

#     .feature-card:hover {
#         transform: translateY(-5px);
#         border-color: #3b82f6;
#         box-shadow: 0 12px 30px rgba(37,99,235,0.15);
#     }

#     .feature-icon {
#         font-size: 30px;
#         margin-bottom: 12px;
#     }

#     .feature-card h3 {
#         color: #f8fafc;
#         font-size: 18px;
#         margin-bottom: 8px;
#     }

#     .feature-card p {
#         color: #94a3b8;
#         font-size: 14px;
#         line-height: 1.6;
#     }

#     .status-label {
#         color: #60a5fa;
#         font-size: 12px;
#         font-weight: 700;
#         letter-spacing: 1px;
#     }

#     .dashboard-footer {
#         text-align: center;
#         color: #64748b;
#         padding: 25px 0;
#         font-size: 12px;
#     }

#     @keyframes fadeIn {
#         from {
#             opacity: 0;
#             transform: translateY(15px);
#         }
#         to {
#             opacity: 1;
#             transform: translateY(0);
#         }
#     }

#     </style>
#     """, unsafe_allow_html=True)

#     # ---------------- GET REPORTS ----------------

#     reports = get_user_reports(st.session_state.user_id)

#     total_reports = len(reports)

#     latest_review = (
#         max(
#             reports,
#             key=lambda report: report.created_at
#         ).created_at.strftime("%d %b %Y")
#         if reports else "No reviews yet"
#     )

#     # ---------------- WELCOME SECTION ----------------

#     st.markdown("""
#     <div class="dashboard-hero">

#         <div class="hero-tag">
#             ● AI DOCUMENT WORKSPACE
#         </div>

#         <h1>Welcome to Your Workspace 👋</h1>

#         <p>
#             Analyze documents, identify inconsistencies,
#             discover important information and manage
#             your document reviews in one place.
#         </p>

#     </div>
#     """, unsafe_allow_html=True)

#     # ---------------- STATISTICS ----------------

#     st.markdown(
#         '<div class="section-heading">Your Overview</div>',
#         unsafe_allow_html=True
#     )

#     c1, c2, c3 = st.columns(3)

#     with c1:
#         st.metric(
#             label="📄 Total Reports",
#             value=total_reports,
#             delta="All saved reports"
#         )

#     with c2:
#         st.metric(
#             label="📅 Latest Review",
#             value=latest_review
#         )

#     with c3:
#         st.metric(
#             label="🤖 AI Workspace",
#             value="Active",
#             delta="Ready to analyze"
#         )

#     # ---------------- QUICK ACTIONS ----------------

#     st.markdown(
#         '<div class="section-heading">Quick Actions</div>',
#         unsafe_allow_html=True
#     )

#     col1, col2 = st.columns(2)

#     with col1:
#         st.markdown("""
#         <div class="feature-card">
#             <div class="feature-icon">📑</div>
#             <div class="status-label">DOCUMENT ANALYSIS</div>
#             <h3>Verify Documents</h3>
#             <p>
#                 Upload PDF, DOCX or TXT files.
#                 Identify missing fields, inconsistencies
#                 and important details.
#             </p>
#         </div>
#         """, unsafe_allow_html=True)

#         if st.button(
#             "Start Verification →",
#             key="dashboard_verify",
#             use_container_width=True
#         ):
#             st.session_state["dashboard_navigation"] = "Verify Documents"
#             st.rerun()

#     with col2:
#         st.markdown("""
#         <div class="feature-card">
#             <div class="feature-icon">🧠</div>
#             <div class="status-label">INTELLIGENT ASSISTANT</div>
#             <h3>Ask AI Assistant</h3>
#             <p>
#                 Ask questions about your documents
#                 and get useful explanations and
#                 document-related insights.
#             </p>
#         </div>
#         """, unsafe_allow_html=True)

#         if st.button(
#             "Open AI Assistant →",
#             key="dashboard_assistant",
#             use_container_width=True
#         ):
#             st.session_state["dashboard_navigation"] = "AI Assistant"
#             st.rerun()

#     # ---------------- RECENT REPORTS ----------------

#     st.markdown(
#         '<div class="section-heading">Recent Activity</div>',
#         unsafe_allow_html=True
#     )

#     if reports:

#         recent_reports = sorted(
#             reports,
#             key=lambda report: report.created_at,
#             reverse=True
#         )

#         for report in recent_reports[:5]:

#             with st.container(border=True):

#                 r1, r2 = st.columns([4, 1])

#                 with r1:
#                     st.markdown("📄 **Document Review**")
#                     st.caption(
#                         f"Created: {report.created_at.strftime('%d %B %Y, %I:%M %p')}"
#                     )

#                 with r2:
#                     st.markdown("🟢 Saved")

#     else:

#         st.info(
#             "📂 No reports available yet. "
#             "Upload your first document to get started!"
#         )

#     # ---------------- IMPORTANT NOTICE ----------------

#     st.markdown("""
#     <div style="
#         background:rgba(20,40,75,0.65);
#         border:1px solid rgba(59,130,246,0.3);
#         border-radius:12px;
#         padding:18px;
#         margin-top:25px;
#     ">
#         <h4 style="color:#93c5fd;margin-top:0;">
#             🛡️ Document Safety Notice
#         </h4>

#         <p style="color:#cbd5e1;font-size:14px;margin-bottom:0;">
#             AI-generated findings are intended for decision support.
#             Always confirm important document information with
#             the issuing organization.
#         </p>
#     </div>
#     """, unsafe_allow_html=True)

#     # ---------------- FOOTER ----------------

#     st.markdown("""
#     <div class="dashboard-footer">
#         AI DOCUMENT ASSISTANT | SMART • SECURE • INTELLIGENT
#     </div>
#     """, unsafe_allow_html=True)

