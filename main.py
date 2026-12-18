import pandas as pd
import joblib
import os
from ml_model import train_model, predict_price

DATA_FILE = "mobile_prices.csv"
MODEL_FILE = "mobile_price_model.pkl"

def load_data():
    try:
        return pd.read_csv(DATA_FILE)
    except FileNotFoundError:
        print(f"Error: {DATA_FILE} was not found.")
        raise SystemExit(1)


def show_all_phones(df):
    print("\n--- MOBILE PRICE LIST ---")
    print(df.to_string(index=False))


def analyze_brands(df):
    print("\n--- AVERAGE PRICE BY BRAND ---")
    result = df.groupby("Brand")["Price_PKR"].mean().sort_values()
    print(result.round(0).to_string())


def find_by_budget(df):
    try:
        budget = float(input("\nEnter your maximum budget (PKR): "))
    except ValueError:
        print("Please enter a valid number.")
        return

    result = df[df["Price_PKR"] <= budget].sort_values("Price_PKR")

    if result.empty:
        print("No phones found within this budget.")
    else:
        print("\n--- PHONES WITHIN YOUR BUDGET ---")
        print(result.to_string(index=False))


def search_brand(df):
    brand = input("\nEnter a brand name: ").strip().lower()

    result = df[df["Brand"].str.lower() == brand]

    if result.empty:
        print("No phones found for that brand.")
    else:
        print(result.to_string(index=False))


def show_statistics(df):
    print("\n--- PRICE STATISTICS ---")

    print(f"Lowest price : PKR {df['Price_PKR'].min():,.0f}")
    print(f"Highest price: PKR {df['Price_PKR'].max():,.0f}")
    print(f"Average price: PKR {df['Price_PKR'].mean():,.0f}")

    cheapest = df.loc[df["Price_PKR"].idxmin()]

    print(f"Cheapest phone: {cheapest['Brand']} {cheapest['Model']}")


def machine_learning_prediction(model):
    predict_price(model)


def main():
    phones = load_data()

    if os.path.exists(MODEL_FILE):
        try:
            model = joblib.load(MODEL_FILE)
            print("\nSaved machine-learning model loaded successfully!")
        except Exception as error:
            print(f"Model loading failed: {error}")
            model = None
    else:
        print("\nTraining machine-learning model...")
        try:
            model = train_model()
            print("Machine-learning model trained successfully!")
        except Exception as error:
            print(f"Model training failed: {error}")
            model = None

    while True:
        print("\n====== MOBILE PRICE ANALYZER ======")
        print("1. Show all mobile phones")
        print("2. Analyze average price by brand")
        print("3. Find phones within budget")
        print("4. Search phones by brand")
        print("5. Show price statistics")
        print("6. Predict mobile price using Machine Learning")
        print("0. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            show_all_phones(phones)

        elif choice == "2":
            analyze_brands(phones)

        elif choice == "3":
            find_by_budget(phones)

        elif choice == "4":
            search_brand(phones)

        elif choice == "5":
            show_statistics(phones)

        elif choice == "6":
            if model is not None:
                machine_learning_prediction(model)
            else:
                print("Machine-learning model is unavailable.")

        elif choice == "0":
            print("Thank you for using Mobile Price Analyzer!")
            break

        else:
            print("Invalid choice. Please select 0 to 6.")


if __name__ == "__main__":
    main()