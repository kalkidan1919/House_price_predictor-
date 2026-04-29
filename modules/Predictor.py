import streamlit as st
import pandas as pd
import joblib
from utils.db_manager import save_prediction

def show():
    # Style labels to match the theme
    st.markdown("<style>label { color: #00D4FF !important; font-weight: bold; }</style>", unsafe_allow_html=True)
    
    st.title("🔮 Premium Property Valuation")
    st.write("Input the features below to generate an AI-powered price estimate.")

    try:
        # Load the entire pipeline (includes scaler/encoder)
        pipeline = joblib.load('model.pkl')
    except:
        st.error("Model brain not found! Please run 'train_model.py' to generate 'model.pkl'.")
        return

    # Use a professional layout with forms
    with st.form("valuation_form"):
        st.subheader("🏠 Property Details")
        col1, col2 = st.columns(2)
        
        with col1:
            area = st.number_input("Total Area (Square Meters)", 50.0, 500.0, 150.0)
            beds = st.slider("Number of Bedrooms", 1, 6, 3)
            baths = st.slider("Number of Bathrooms", 1, 4, 2)
            floors = st.number_input("Number of Floors", 1, 3, 1)
            age = st.slider("Property Age (Years)", 0, 50, 10)
            condition = st.selectbox("Overall Condition", ["New", "Renovated", "Old"])

        with col2:
            city = st.selectbox("Location / City Name", ["Downtown", "Suburbs", "Uptown", "Greenville", "Riverside"])
            dist = st.number_input("Distance to City Center (km)", 0.0, 30.0, 5.0)
            crime = st.slider("Safety Score (Crime Rate Index)", 0.0, 10.0, 1.0)
            quality = st.selectbox("Construction Material Quality", ["Standard", "Premium", "Luxury"])
            pool = st.selectbox("Does it have a Swimming Pool?", ["Yes", "No"])
            garage = st.number_input("Garage Size (Car Capacity)", 0, 4, 1)

        st.subheader("⚡ Utilities & Extras")
        col3, col4 = st.columns(2)
        with col3:
            internet = st.selectbox("Internet Connectivity", ["Fiber", "DSL", "None"])
            electricity = st.selectbox("Electricity Availability", ["Stable", "Unstable"])
            water = st.selectbox("Water Supply", ["Continuous", "Intermittent"])
        with col4:
            econ = st.selectbox("Neighborhood Economic Level", ["Low", "Medium", "High"])
            pop = st.number_input("Population Density", 500, 10000, 5000)
            balcony = st.selectbox("Private Balcony?", ["Yes", "No"])
            garden = st.selectbox("Has Garden/Yard?", ["Yes", "No"])
            parking = st.selectbox("Parking Available?", ["Yes", "No"])

        # Hidden features that the model needs but are less critical for user input
        nearby_schools = 5
        nearby_hospitals = 2

        submit = st.form_submit_button("GENERATE AI VALUATION")

    if submit:
        # Create a DataFrame with the same columns as used during training
        input_data = pd.DataFrame([{
            'Area_sqm': area,
            'Bedrooms': beds,
            'Bathrooms': baths,
            'Floors': floors,
            'Age': age,
            'Condition': condition,
            'City': city,
            'Dist_to_Center': dist,
            'Nearby_Schools': nearby_schools,
            'Nearby_Hospitals': nearby_hospitals,
            'Crime_Rate': crime,
            'Parking': parking,
            'Garden': garden,
            'Pool': pool,
            'Garage_Size': garage,
            'Balcony': balcony,
            'Electricity': electricity,
            'Water_Supply': water,
            'Internet': internet,
            'Material_Quality': quality,
            'Pop_Density': pop,
            'Economic_Level': econ
        }])

        try:
            # Predict using the loaded pipeline
            prediction = pipeline.predict(input_data)[0]
            
            st.markdown("---")
            st.balloons()
            st.success(f"### Estimated Market Valuation: ${prediction:,.2F}")
            
            # Save to history
            save_prediction(st.session_state['username'], prediction)
            st.info("Record saved to history for comparison.")
            
        except Exception as e:
            st.error(f"Prediction failed: {e}")
