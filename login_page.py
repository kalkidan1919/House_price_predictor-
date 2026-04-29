import streamlit as st
from utils.db_manager import init_db, login_user, add_user

def show():
    # --- PREMIUM DESIGN SYSTEM ---
    BG_IMAGE_URL = "https://images.pexels.com/photos/106399/pexels-photo-106399.jpeg"
    
    # Custom CSS for Glassmorphism and Perfect Centering
    st.markdown(f"""
    <style>
        /* Modern font import */
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Roboto:wght@300;400;700&display=swap');

        /* Background logic */
        [data-testid="stAppViewContainer"] {{
            background: linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 0, 0.6)), 
            url("{BG_IMAGE_URL}");
            background-size: cover;
            background-position: center;
            overflow: hidden; /* Disable overall page scroll if desired */
        }}

        /* Center everything perfectly */
        .main .block-container {{
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            max-width: 100% !important;
            padding: 0 !important;
        }}

        /* Glassmorphism Logic for the Login Box */
        div.stVerticalBlock > div:has(div.stTabs) {{
            background: rgba(255, 255, 255, 0.05) !important;
            backdrop-filter: blur(20px) !important;
            -webkit-backdrop-filter: blur(20px);
            border-radius: 30px !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            padding: 40px !important;
            width: 480px !important;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.8) !important;
            overflow: hidden !important; /* No scroll inside the box */
        }}

        /* Typography */
        h1 {{
            font-family: 'Orbitron', sans-serif;
            font-size: 2.2rem !important;
            text-align: center;
            background: linear-gradient(90deg, #00D4FF, #00FFFF);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 30px !important;
            text-transform: uppercase;
            letter-spacing: 2px;
        }}

        label p {{
            color: #00D4FF !important;
            font-family: 'Roboto', sans-serif;
            font-size: 1rem !important;
            font-weight: 700 !important;
        }}

        /* Inputs */
        input {{
            background-color: rgba(255, 255, 255, 0.07) !important;
            border: 1px solid rgba(0, 212, 255, 0.3) !important;
            border-radius: 12px !important;
            color: white !important;
            padding: 12px !important;
        }}

        /* Tabs styling */
        .stTabs [data-baseweb="tab-list"] {{
            gap: 40px;
            margin-bottom: 20px;
        }}
        .stTabs [data-baseweb="tab"] {{
            height: 50px;
            background-color: transparent !important;
            border: none !important;
            color: rgba(255,255,255,0.5) !important;
            font-weight: 700 !important;
            font-size: 1.1rem !important;
        }}
        .stTabs [aria-selected="true"] {{
            color: #00D4FF !important;
            border-bottom: 3px solid #00D4FF !important;
        }}

        /* Button Styling */
        .stButton button {{
            background: linear-gradient(45deg, #00D4FF, #008CBA) !important;
            color: white !important;
            border: none !important;
            border-radius: 12px !important;
            height: 50px !important;
            font-weight: 800 !important;
            text-transform: uppercase !important;
            letter-spacing: 1px !important;
            transition: 0.3s all ease !important;
            width: 100% !important;
            margin-top: 20px !important;
        }}
        .stButton button:hover {{
            transform: scale(1.02);
            box-shadow: 0 0 20px rgba(0, 212, 255, 0.5);
        }}

        /* Hide Streamlit components */
        #MainMenu, footer, header {{visibility: hidden;}}
    </style>
    """, unsafe_allow_html=True)
    
    init_db()

    # --- BRANDING & FORM ---
    # We wrap the whole content to ensure centering via CSS
    with st.container():
        st.markdown('<h1>Property Engine</h1>', unsafe_allow_html=True)
        
        tabs = st.tabs(["🔒 LOGIN", "📝 SIGN UP"])
        
        with tabs[0]:
            u_log = st.text_input("Username", key="l_u", placeholder="Enter your username")
            p_log = st.text_input("Password", type="password", key="l_p", placeholder="••••••••")
            if st.button("Access Dashboard", key="btn_login"):
                if u_log and p_log:
                    if login_user(u_log, p_log):
                        st.session_state['logged_in'] = True
                        st.session_state['username'] = u_log
                        st.rerun()
                    else:
                        st.error("Access Denied: Invalid Credentials")
                else:
                    st.warning("Please provide credentials")

        with tabs[1]:
            u_reg = st.text_input("New Username", key="r_u", placeholder="Choose a username")
            p_reg = st.text_input("New Password", type="password", key="r_p", placeholder="Create a password")
            p_conf = st.text_input("Confirm Password", type="password", key="r_pc", placeholder="Repeat password")
            
            if st.button("Initialize Account", key="btn_reg"):
                if p_reg != p_conf:
                    st.error("Registration Error: Passwords mismatch")
                elif u_reg and p_reg:
                    try:
                        add_user(u_reg, p_reg)
                        st.success("Account Initialized! Proceed to Login.")
                    except:
                        st.error("System Error: Username already registered")
                else:
                    st.warning("All parameters required")

if __name__ == '__main__':
    show()
