import streamlit as st
from sqlalchemy.exc import IntegrityError
from werkzeug.security import generate_password_hash, check_password_hash
from database import SessionLocal, User

def login_form():
    with st.form("login_form"):
        email = st.text_input("Email").strip().lower()
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login", use_container_width=True)
    if submitted:
        with SessionLocal() as db:
            user = db.query(User).filter_by(email=email).first()
            if user and check_password_hash(user.password_hash, password):
                st.session_state.user_id = user.id
                st.session_state.user_email = user.email
                st.rerun()
            else:
                st.error("Invalid email or password.")

def signup_form():
    with st.form("signup_form"):
        email = st.text_input("Email address").strip().lower()
        password = st.text_input("Password", type="password")
        confirm = st.text_input("Confirm password", type="password")
        submitted = st.form_submit_button("Create account", use_container_width=True)
    if submitted:
        if not email or "@" not in email:
            st.error("Enter a valid email address.")
        elif len(password) < 8:
            st.error("Use a password with at least 8 characters.")
        elif password != confirm:
            st.error("Passwords do not match.")
        else:
            try:
                with SessionLocal() as db:
                    db.add(User(email=email, password_hash=generate_password_hash(password)))
                    db.commit()
                st.success("Account created. Open the Login tab to sign in.")
            except IntegrityError:
                st.error("An account with that email already exists.")

def logout():
    st.session_state.user_id = None
    st.session_state.user_email = None
    st.session_state.pop("active_document_text", None)
    st.session_state.pop("active_document_name", None)
