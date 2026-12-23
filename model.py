"""Data loading and model pipeline shared by the app, evaluation and notebook."""

from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

HERE = Path(__file__).parent
CATEGORICAL = ["Gender", "Customer Type", "Type of Travel", "Class"]
TARGET = "satisfaction"


def load(name):
    """Read train.csv or test.csv. Returns (features, y) with y=1 for satisfied."""
    df = pd.read_csv(HERE / name, index_col=0).drop(columns="id")
    # train.csv has tabs where spaces belong, plus trailing tabs on the labels.
    df.columns = [c.replace("\t", " ").strip() for c in df.columns]
    for column in CATEGORICAL + [TARGET]:
        df[column] = df[column].str.replace("\t", " ").str.strip()
    labels = df.pop(TARGET).map({"neutral or dissatisfied": 0, "satisfied": 1})
    if labels.isna().any():
        raise ValueError(f"Unexpected satisfaction label in {name}")
    return df, labels.astype(int)


def make_pipeline(estimator=None):
    """Preprocessing plus estimator, so nothing is fitted outside the training data."""
    preprocess = ColumnTransformer(
        [("categorical", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL)],
        remainder=Pipeline(
            [("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())]
        ),
        sparse_threshold=0,
    )
    if estimator is None:
        estimator = HistGradientBoostingClassifier(random_state=42)
    return Pipeline([("preprocess", preprocess), ("model", estimator)])
