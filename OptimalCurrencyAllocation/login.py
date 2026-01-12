# login.py
import streamlit as st

def login_page():
    st.title("Login Page")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    
    if st.button("Login"):
        if username == "admin" and password == "admin":
            st.session_state.logged_in = True
            st.session_state.current_page = "recommendations"
            st.rerun()
        else:
            st.error("Invalid username or password")

def main():
    # Initialize session state variables
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "login"
    
    # Page routing logic
    if st.session_state.current_page == "login":
        login_page()
    elif st.session_state.current_page == "recommendations":
        import recommendations
        recommendations.main()
    elif st.session_state.current_page == "dashboard":
        import dashboard
        dashboard.main()

if __name__ == "__main__":
    main()