from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report


def evaluate_model(
    y_test,
    predictions
):

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    print(
        f"Accuracy: {accuracy:.4f}"
    )

    print(
        classification_report(
            y_test,
            predictions
        )
    )