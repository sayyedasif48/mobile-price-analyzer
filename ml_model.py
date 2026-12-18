import pandas as pd
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

DATA_FILE = "mobile_prices.csv"
MODEL_FILE = "mobile_price_model.pkl"

def train_model():

    # Load dataset
    df = pd.read_csv(DATA_FILE)

    # Input features
    X = df[["Brand", "RAM_GB", "Storage_GB"]]

    # Target variable
    y = df["Price_PKR"]

    # Preprocessing
    preprocessor = ColumnTransformer(
        transformers=[
            ("brand", OneHotEncoder(handle_unknown="ignore"), ["Brand"])
        ],
        remainder="passthrough"
    )

    # Machine Learning model
    model = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", RandomForestRegressor(
            n_estimators=100,
            random_state=42
        ))
    ])

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )

    # Train model
    model.fit(X_train, y_train)

    # Evaluate model
    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = mean_squared_error(y_test, predictions) ** 0.5
    r2 = r2_score(y_test, predictions)

    print("\n--- MODEL EVALUATION ---")
    print(f"Mean Absolute Error: PKR {mae:,.2f}")
    print(f"Root Mean Squared Error: PKR {rmse:,.2f}")
    print(f"R2 Score: {r2:.2f}")

       # Train final model using all records
    model.fit(X, y)

    joblib.dump(model, MODEL_FILE)
    print(f"Model saved successfully as {MODEL_FILE}")

    return model

def predict_price(model):

    print("\n--- MOBILE PRICE PREDICTION ---")

    brand = input("Enter mobile brand: ").strip().title()

    try:
        ram = float(input("Enter RAM (GB): "))
        storage = float(input("Enter Storage (GB): "))

    except ValueError:
        print("Please enter valid numeric values.")
        return

    phone = pd.DataFrame({
        "Brand": [brand],
        "RAM_GB": [ram],
        "Storage_GB": [storage]
    })

    prediction = model.predict(phone)[0]

    print("\nPredicted Mobile Price:")
    print(f"PKR {prediction:,.0f}")

    print("\nNote: This is an experimental estimate.")