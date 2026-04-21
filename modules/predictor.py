import pandas as pd
from sklearn.linear_model import LinearRegression


def load_data():

    df = pd.read_csv("data/expenses_sample.csv")

    return df


def train_and_predict():

    df = load_data()

    X = df[["month"]]

    predictions = {}

    for column in df.columns:

        if column != "month":

            y = df[column]

            model = LinearRegression()

            model.fit(X, y)

            next_month = pd.DataFrame([[7]], columns=["month"])

            pred = model.predict(next_month)[0]

            predictions[column] = round(pred, 2)

    return predictions