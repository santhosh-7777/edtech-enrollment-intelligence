import joblib


def load_model(path):

    return joblib.load(path)


def predict_lead(
    model,
    data
):

    prediction = model.predict(data)

    probability = model.predict_proba(data)

    return prediction, probability