import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def train_model():
    data_file = Path("data/processed/cleaned_crypto_data.csv")

    if not data_file.exists():
        raise FileNotFoundError()

    data = pd.read_csv(data_file)

    features = [
        "current_price",
        "market_cap",
        "total_volume",
        "price_change_percentage_24h",
        "sentiment_score"
    ]

    target = "trend"

    X = data[features]
    y = data[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\n--- CryptoSight Model Results ---")
    print("Predictions:", predictions)
    print("Actual:     ", y_test.values)
    print("Accuracy:", round(accuracy, 2))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    print("\nClassification Report:")
    print(classification_report(y_test, predictions))

    print("\nFeature Importance:")
    for feature, importance in zip(features, model.feature_importances_):
        print(f"{feature}: {round(importance, 3)}")


if __name__ == "__main__":
    train_model()