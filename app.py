import streamlit as st
import os

# 1. Setup Session State
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

# 2. Define the Page Loading Functions
def login_screen():
    import login_page
    login_page.show()

def dashboard():
    # Make sure your folder is named 'modules' and has an __init__.py file!
    import modules.Dashboard as Dashboard
    Dashboard.show()

def predictor():
    import modules.Predictor as Predictor
    Predictor.show()

def history():
    import modules.History as History
    History.show()

# 3. DYNAMIC NAVIGATION (The "Locked" Sidebar)
if not st.session_state['logged_in']:
    # ONLY show login if not authenticated
    pg = st.navigation([st.Page(login_screen, title="System Entry", icon="🔒")])
else:
    # SHOW ALL features only after login
    pg = st.navigation([
        st.Page(dashboard, title="Market Dashboard", icon="📊"),
        st.Page(predictor, title="Valuation Tool", icon="🏠"),
        st.Page(history, title="User History", icon="⏳")
    ])

pg.run()
