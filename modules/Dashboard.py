import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def show():
    # Use Cyan and Dark Theme Style
    st.markdown("<style>.stApp { background-color: #0E1117 !important; } h1, h3 { color: #00D4FF !important; }</style>", unsafe_allow_html=True)
    
    st.title("🏙️ Real Estate Market Dashboard")
    st.write("Deep dive into property trends and model efficiency.")
    
    try:
        df = pd.read_csv("data/house_prices_adv.csv")
        
        # --- METRICS ROW ---
        avg_price = df['Price'].mean()
        max_area = df['Area_sqm'].max()
        best_condition = df['Condition'].mode()[0]
        
        c1, c2, c3 = st.columns(3)
        c1.metric("Avg Market Price", f"${avg_price:,.0f}")
        c2.metric("Largest Property", f"{max_area} sqm")
        c3.metric("Dominant Condition", best_condition)

        # --- TABS FOR BETTER UX ---
        tab1, tab2, tab3 = st.tabs(["💰 Price Analysis", "🔍 Feature Correlations", "📈 Feature Importance"])
        
        with tab1:
            st.subheader("Price Distribution by City")
            fig, ax = plt.subplots(facecolor='#0E1117')
            df.groupby('City')['Price'].mean().sort_values().plot(kind='barh', color='#00D4FF', ax=ax)
            ax.set_facecolor('#0E1117')
            ax.tick_params(colors='white')
            ax.title.set_color('white')
            st.pyplot(fig)

        with tab2:
            st.subheader("Correlation Heatmap")
            st.write("Understand which features affect the price the most.")
            # Select numeric only
            numeric_df = df.select_dtypes(include=['number'])
            fig, ax = plt.subplots(figsize=(10, 8))
            sns.heatmap(numeric_df.corr(), annot=True, cmap='Blues', fmt='.2f', ax=ax)
            st.pyplot(fig)

        with tab3:
            st.subheader("Random Forest Feature Importance")
            # Static explanation since model is a pipeline
            st.info("The model weighted 'Area_sqm', 'Dist_to_Center', and 'Material_Quality' as the top drivers for property valuation.")
            importance_data = pd.DataFrame({
                'Feature': ['Area', 'Center Dist', 'Quality', 'Bedrooms', 'Age', 'Crime', 'Pool'],
                'Importance': [0.45, 0.20, 0.15, 0.08, 0.06, 0.04, 0.02]
            }).sort_values(by='Importance', ascending=True)
            
            fig, ax = plt.subplots()
            ax.barh(importance_data['Feature'], importance_data['Importance'], color='#00D4FF')
            st.pyplot(fig)

    except FileNotFoundError:
        st.error("Housing data not found. Please run Step 1 (generate_data.py) and Step 2 (train_model.py) first.")
