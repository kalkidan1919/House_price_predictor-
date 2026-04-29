import pandas as pd
import numpy as np
import os

# Set seed for reproducibility
np.random.seed(42)

def generate_house_data(n_samples=2000):
    # --- Basic Features ---
    area = np.random.normal(150, 50, n_samples).clip(50, 500)
    bedrooms = np.random.randint(1, 6, n_samples)
    bathrooms = np.random.randint(1, 4, n_samples)
    floors = np.random.randint(1, 4, n_samples)
    age = np.random.randint(0, 50, n_samples)
    condition_map = {0: 'Old', 1: 'Renovated', 2: 'New'}
    condition_codes = np.random.randint(0, 3, n_samples)
    condition = [condition_map[c] for c in condition_codes]

    # --- Location Features ---
    cities = ['Downtown', 'Suburbs', 'Uptown', 'Greenville', 'Riverside']
    city_name = np.random.choice(cities, n_samples)
    dist_to_center = np.random.uniform(0.5, 30, n_samples)
    nearby_schools = np.random.randint(0, 10, n_samples)
    nearby_hospitals = np.random.randint(0, 5, n_samples)
    crime_rate = np.random.uniform(0.1, 10, n_samples)

    # --- Structural Features ---
    parking = np.random.choice(['Yes', 'No'], n_samples)
    garden = np.random.choice(['Yes', 'No'], n_samples)
    pool = np.random.choice(['Yes', 'No'], n_samples, p=[0.2, 0.8])
    garage_size = np.random.randint(0, 4, n_samples)
    balcony = np.random.choice(['Yes', 'No'], n_samples)

    # --- Utility & Quality ---
    electricity = np.random.choice(['Stable', 'Unstable'], n_samples, p=[0.9, 0.1])
    water = np.random.choice(['Continuous', 'Intermittent'], n_samples, p=[0.95, 0.05])
    internet = np.random.choice(['Fiber', 'DSL', 'None'], n_samples, p=[0.7, 0.2, 0.1])
    material_quality = np.random.choice(['Standard', 'Premium', 'Luxury'], n_samples)

    # --- Advanced Features ---
    pop_density = np.random.uniform(500, 10000, n_samples)
    economic_level = np.random.choice(['Low', 'Medium', 'High'], n_samples)

    # -- Building the DataFrame --
    df = pd.DataFrame({
        'Area_sqm': area,
        'Bedrooms': bedrooms,
        'Bathrooms': bathrooms,
        'Floors': floors,
        'Age': age,
        'Condition': condition,
        'City': city_name,
        'Dist_to_Center': dist_to_center,
        'Nearby_Schools': nearby_schools,
        'Nearby_Hospitals': nearby_hospitals,
        'Crime_Rate': crime_rate,
        'Parking': parking,
        'Garden': garden,
        'Pool': pool,
        'Garage_Size': garage_size,
        'Balcony': balcony,
        'Electricity': electricity,
        'Water_Supply': water,
        'Internet': internet,
        'Material_Quality': material_quality,
        'Pop_Density': pop_density,
        'Economic_Level': economic_level
    })

    # --- TARGET GENERATION (Price) ---
    # Base price + contributions from features
    base_price = 50000
    price = base_price + \
            (area * 1000) + \
            (bedrooms * 5000) + \
            (bathrooms * 7000) + \
            (floors * 10000) - \
            (age * 500) - \
            (dist_to_center * 2000) + \
            (nearby_schools * 3000) - \
            (crime_rate * 1000) + \
            (garage_size * 4000)
    
    # Categorical adjustments
    price += np.where(df['Condition'] == 'New', 20000, 0)
    price += np.where(df['Condition'] == 'Renovated', 10000, 0)
    price += np.where(df['Pool'] == 'Yes', 25000, 0)
    price += np.where(df['Material_Quality'] == 'Luxury', 40000, 0)
    price += np.where(df['Material_Quality'] == 'Premium', 15000, 0)
    price += np.where(df['Economic_Level'] == 'High', 30000, 0)
    price += np.where(df['Internet'] == 'Fiber', 5000, 0)
    
    # Adding some noise
    noise = np.random.normal(0, 10000, n_samples)
    df['Price'] = (price + noise).clip(30000)

    return df

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    df = generate_house_data(2000)
    df.to_csv("data/house_prices_adv.csv", index=False)
    print(f"Generated {len(df)} rows of advanced house price data in data/house_prices_adv.csv")
    print(df.head())
