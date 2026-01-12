import streamlit as st

# MUST be the first Streamlit command
st.set_page_config(
    page_title="Currency Portfolio Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'current_page' not in st.session_state:
    st.session_state.current_page = "login"

# Page routing
if not st.session_state.logged_in:
    import login
    login.login_page()
elif st.session_state.current_page == "recommendations":
    import recommendations
    recommendations.main()
elif st.session_state.current_page == "dashboard":
    import dashboard
    dashboard.main()