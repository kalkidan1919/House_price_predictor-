import streamlit as st
from utils.db_manager import get_user_history

def show():
    st.markdown("<style>.stApp { background-color: #0E1117 !important; } h1, p { color: #00D4FF !important; } </style>", unsafe_allow_html=True)
    
    st.title("Valuation History")
    st.write(f"Session history for user: {st.session_state['username']}")

    data = get_user_history(st.session_state['username'])
    if not data.empty:
        # Professional display
        display = data[['timestamp', 'prediction']].rename(columns={
            'timestamp': 'Analysis Date', 
            'prediction': 'Valuation Result ($)'
        })
        
        # Format the numbers for readability
        display['Valuation Result ($)'] = display['Valuation Result ($)'].apply(lambda x: f"${x:,.2f}")
        
        st.dataframe(display, use_container_width=True)
    else:
        st.info("No valuation records found yet. Use the Prediction Tool to generate your first estimate!")
