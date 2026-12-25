import streamlit as st


def init_session():
    """Set up the login values the first time the app runs."""
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
        st.session_state["username"] = ""
        st.session_state["role"] = ""


def log_in(username, role):
    """Remember who is logged in."""
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role


def log_out():
    """Forget the logged in user."""
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.session_state["role"] = ""

def require_login():
    """Stop the page and show a message if nobody is logged in."""
    init_session()
    if not st.session_state["logged_in"]:
        st.warning("Please log in first on the main page.")
        st.stop()

def require_admin():
    """Stop the page and show a message if the user is not an admin."""
    require_login()
    if st.session_state["role"] != "admin":
        st.error("Only an admin can use this page.")
        st.stop()