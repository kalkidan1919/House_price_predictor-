import pandas as pd
import numpy as np
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Load Data
# Note: Ensure you run generate_data.py first to create this file!
try:
    df = pd.read_csv("data/house_prices_adv.csv")
except FileNotFoundError:
    print("Error: data/house_prices_adv.csv not found. Please run generate_data.py first.")
    exit()

# 2. Pre-processing / Feature Engineering
# (Optional) Create a feature to see how price relates to size
df['Price_per_Sqm'] = df['Price'] / df['Area_sqm']

# 3. Prepare Features (X) and Target (y)
X = df.drop(['Price', 'Price_per_Sqm'], axis=1)
y = df['Price']

# Split data: 80% Training, 20% Testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Define Preprocessing for Numerical and Categorical data
numeric_features = X.select_dtypes(include=['int64', 'float64']).columns
categorical_features = X.select_dtypes(include=['object']).columns

numeric_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler())
])

categorical_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('onehot', OneHotEncoder(handle_unknown='ignore'))
])

preprocessor = ColumnTransformer(
    transformers=[
        ('num', numeric_transformer, numeric_features),
        ('cat', categorical_transformer, categorical_features)
    ])

# 5. Model Selection - Let's test multiple models
models = {
    'Linear Regression': LinearRegression(),
    'Decision Tree': DecisionTreeRegressor(random_state=42),
    'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
    'Gradient Boosting': GradientBoostingRegressor(random_state=42)
}

results = {}

print("\nStarting Model Training and Comparison...")

for name, model in models.items():
    # Build the full pipeline: Preprocessing + Model
    clf = Pipeline(steps=[('preprocessor', preprocessor),
                          ('model', model)])
    
    # Train the model
    clf.fit(X_train, y_train)
    
    # Make predictions
    predictions = clf.predict(X_test)
    
    # Calculate Metrics
    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, predictions)
    
    results[name] = {
        'MAE': mae,
        'MSE': mse,
        'RMSE': rmse,
        'R2': r2,
        'pipeline': clf
    }
    
    print(f"Finished {name}")

# 6. Display Evaluation Metrics (To impress your teacher)
print("\n--- Evaluation Results ---")
print(f"{'Model':<20} | {'MAE':<10} | {'RMSE':<10} | {'R2 Score':<10}")
print("-" * 55)

for name, metrics in results.items():
    print(f"{name:<20} | ${metrics['MAE']:<9.0f} | ${metrics['RMSE']:<9.0f} | {metrics['R2']:<10.4f}")

# 7. Identify the Best Model
best_model_name = max(results, key=lambda x: results[x]['R2'])
print(f"\nBest Performing Model: {best_model_name}")

# 8. Save the best pipeline (Brain)
joblib.dump(results[best_model_name]['pipeline'], "model.pkl")
print(f"Successfully saved {best_model_name} as 'model.pkl'")
