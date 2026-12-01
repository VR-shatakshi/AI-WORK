import streamlit as st
from auth import login_form, signup_form, logout
from database import init_db, get_user_reports
from pages.dashboard import show_dashboard
from pages.verify import show_verification
from pages.assistant import show_assistant
from pages.history import show_history

st.set_page_config(page_title="AI Document Assistant", page_icon="🛡️", layout="wide")
init_db()

if "user_id" not in st.session_state:
    st.session_state.user_id = None
if "user_email" not in st.session_state:
    st.session_state.user_email = None

# if not st.session_state.user_id:
#     st.title("🛡️ AI Document Assistant")
#     st.caption("Analyze documents, identify inconsistencies, and get clear next steps.")
#     login_tab, signup_tab = st.tabs(["Login", "Create account"])
#     with login_tab:
#         login_form()
#     with signup_tab:
#         signup_form()
#     st.stop()


# LOGIN / SIGNUP PAGE

# ---------------- LOGIN / SIGNUP PAGE ----------------

if not st.session_state.user_id:

    st.markdown("""
    <style>
    /* Main background */
    .stApp {
        background:
            radial-gradient(circle at 15% 20%, rgba(37,99,235,.16), transparent 30%),
            radial-gradient(circle at 85% 80%, rgba(29,78,216,.12), transparent 30%),
            #05070d !important;
        color: #f8fafc !important;
    }

    [data-testid="stHeader"] {
        background: transparent !important;
    }

    .block-container {
        max-width: 1150px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    /* Brand section */
    .brand-section {
        text-align: center;
        padding: 35px 10px 25px;
    }

    .brand-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 76px;
        height: 76px;
        border-radius: 22px;
        background: linear-gradient(135deg, #2563eb, #60a5fa);
        box-shadow: 0 0 35px rgba(37,99,235,.35);
        font-size: 38px;
        margin-bottom: 18px;
    }

    .brand-title {
        color: #60a5fa !important;
        font-size: 42px;
        font-weight: 800;
        letter-spacing: -1.5px;
        margin: 0;
    }

    .brand-subtitle {
        color: #94a3b8 !important;
        font-size: 15px;
        margin-top: 12px;
    }

    .brand-highlight {
        color: #ffffff;
    }

    /* Authentication card */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(15, 23, 42, .88) !important;
        border: 1px solid rgba(96,165,250,.22) !important;
        border-radius: 22px !important;
        box-shadow: 0 20px 70px rgba(0,0,0,.45);
        padding: 20px !important;
    }

    /* Headings and labels */
    h2, h3, h4 {
        color: #60a5fa !important;
        font-weight: 700 !important;
    }

    p, label, [data-testid="stWidgetLabel"] {
        color: #cbd5e1 !important;
    }

    /* Input fields */
    .stTextInput input,
    .stPasswordInput input {
        background: #080e1b !important;
        color: #ffffff !important;
        border: 1px solid #263653 !important;
        border-radius: 10px !important;
        padding: 13px !important;
    }

    .stTextInput input:focus,
    .stPasswordInput input:focus {
        border: 1px solid #3b82f6 !important;
        box-shadow: 0 0 0 2px rgba(59,130,246,.15) !important;
    }

    /* Buttons */
    .stButton button {
        background: linear-gradient(135deg, #2563eb, #3b82f6) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        min-height: 45px;
        font-weight: 700 !important;
        transition: all .2s ease;
    }

    .stButton button:hover {
        background: linear-gradient(135deg, #1d4ed8, #2563eb) !important;
        box-shadow: 0 5px 22px rgba(37,99,235,.35);
        transform: translateY(-1px);
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        border-bottom: 1px solid #263653;
    }

    .stTabs [data-baseweb="tab"] {
        color: #94a3b8 !important;
        font-weight: 600;
    }

    .stTabs [aria-selected="true"] {
        color: #60a5fa !important;
        border-bottom: 2px solid #3b82f6 !important;
    }

    /* Footer */
    .auth-footer {
        text-align: center;
        color: #64748b;
        font-size: 12px;
        padding-top: 30px;
    }

    .auth-footer span {
        color: #60a5fa;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="brand-section">
        <div class="brand-icon">🛡️</div>
        <h1 class="brand-title">AI Document Assistant</h1>
        <p class="brand-subtitle">
            Intelligent document analysis.
            <span class="brand-highlight">Secure. Smart. Simple.</span>
        </p>
    </div>
    """, unsafe_allow_html=True)

    left, center, right = st.columns([1, 1.4, 1])

    with center:
        with st.container(border=True):

            login_tab, signup_tab = st.tabs([
                "🔐  LOGIN",
                "✨  CREATE ACCOUNT"
            ])

            with login_tab:
                st.markdown("### Welcome Back")
                st.caption("Sign in to continue to your document workspace.")
                login_form()

            with signup_tab:
                st.markdown("### Create Your Account")
                st.caption("Get started with intelligent document verification.")
                signup_form()

    st.markdown("""
    <div class="auth-footer">
        Protected workspace · Powered by <span>AI</span>
    </div>
    """, unsafe_allow_html=True)

    st.stop()

# ==============================
# PROFESSIONAL TOP NAVIGATION
# ==============================

st.markdown("""
<style>

/* Hide Streamlit's default sidebar */
[data-testid="stSidebar"] {
    display: none;
}

/* Remove unnecessary top spacing */
.block-container {
    padding-top: 1.5rem;
    max-width: 1500px;
}

/* Navigation container */
.nav-container {
    background: #171717;
    border: 1px solid #333333;
    border-radius: 14px;
    padding: 12px 20px;
    margin-bottom: 35px;
}

/* Brand */
.nav-brand {
    font-size: 21px;
    font-weight: 800;
    color: #ffffff;
    white-space: nowrap;
}

/* User info */
.nav-user {
    color: #aaaaaa;
    font-size: 13px;
    text-align: right;
}

/* Navigation radio buttons */
div[data-testid="stRadio"] > div {
    display: flex;
    flex-direction: row;
    align-items: center;
    justify-content: center;
    gap: 12px;
    flex-wrap: nowrap;
}

/* Navigation labels */
div[data-testid="stRadio"] label {
    background: transparent;
    border: 1px solid transparent;
    border-radius: 8px;
    padding: 8px 15px;
    color: #aaaaaa !important;
    white-space: nowrap;
    transition: all 0.2s ease;
}

/* Hover effect */
div[data-testid="stRadio"] label:hover {
    background: #303030;
    color: white !important;
}

/* Selected navigation */
div[data-testid="stRadio"] label:has(input:checked) {
    background: #ffffff;
    color: #000000 !important;
    border-radius: 8px;
}

/* Hide radio circles */
div[data-testid="stRadio"] input {
    display: none;
}

/* Buttons */
.stButton button {
    background: #ffffff;
    color: #000000;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

.stButton button:hover {
    background: #cccccc;
    color: #000000;
}

</style>
""", unsafe_allow_html=True)


# TOP HEADER
with st.container():

    st.markdown('<div class="nav-container">', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([2, 5, 2])

    with col1:
        st.markdown(
            '<div class="nav-brand">⬡ DOCUMENT AI</div>',
            unsafe_allow_html=True
        )

    with col2:
        page = st.radio(
            "Navigation",
            [
                "Dashboard",
                "Verify document",
                "Ask AI",
                "Report history"
            ],
            horizontal=True,
            label_visibility="collapsed"
        )

    with col3:
        st.markdown(
            f'<div class="nav-user">SIGNED IN AS<br>'
            f'<b>{st.session_state.user_email}</b></div>',
            unsafe_allow_html=True
        )

        if st.button("Logout", use_container_width=True):
            logout()
            st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)


# ==============================
# PAGE ROUTING
# ==============================

if page == "Dashboard":
    show_dashboard()

elif page == "Verify document":
    show_verification()

elif page == "Ask AI":
    show_assistant()

elif page == "Report history":
    show_history()

# with st.sidebar:
#     st.title("🛡️ Document AI")
#     st.caption(f"Signed in as {st.session_state.user_email}")
#     page = st.radio("Navigation", ["Dashboard", "Verify document", "Ask AI", "Report history"])
#     st.divider()
#     if st.button("Log out", use_container_width=True):
#         logout()
#         st.rerun()

# if page == "Dashboard":
#     show_dashboard()
# elif page == "Verify document":
#     show_verification()
# elif page == "Ask AI":
#     show_assistant()
# elif page == "Report history":
#     show_history()




