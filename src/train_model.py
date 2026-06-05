import joblib

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

from data_preprocessing import preprocess_data

from feature_engineering import encode_features

from evaluate_model import evaluate_model

from utils import load_data
from utils import show_shape

from config import DATA_PATH
from config import MODEL_PATH
from config import TEST_SIZE
from config import RANDOM_STATE


df = load_data(DATA_PATH)

show_shape(df)

df = preprocess_data(df)

df, encoders = encode_features(df)

X = df.drop(
    "Converted",
    axis=1
)

y = df["Converted"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=TEST_SIZE,
    random_state=RANDOM_STATE
)

model = RandomForestClassifier(
    n_estimators=200,
    random_state=RANDOM_STATE
)

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

evaluate_model(
    y_test,
    predictions
)

joblib.dump(
    model,
    MODEL_PATH
)

print(
    "Model Saved Successfully!"
)