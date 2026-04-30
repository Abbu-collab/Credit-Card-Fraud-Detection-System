from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.model import train_model
from src.evaluate import evaluate_model
from src.utils import print_separator

def main():
    print_separator()
    print("CREDIT CARD FRAUD DETECTION SYSTEM")
    print_separator()

    # Load Data
    df = load_data("data/creditcard.csv")

    print_separator()

    # Preprocess
    X, y = preprocess_data(df)

    print_separator()

    # Train Model
    model, X_test, y_test = train_model(X, y)

    print_separator()

    # Evaluate
    evaluate_model(model, X_test, y_test)

    print_separator()
    print("Project completed successfully!")

if __name__ == "__main__":
    main()