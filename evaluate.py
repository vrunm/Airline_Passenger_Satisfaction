"""Compare models: 5-fold CV on train.csv, then one score each on test.csv."""

import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier

from model import load, make_pipeline

MODELS = {
    "Majority class baseline": DummyClassifier(),
    "Logistic regression": LogisticRegression(max_iter=1000),
    "K-nearest neighbours": KNeighborsClassifier(),
    "Decision tree": DecisionTreeClassifier(random_state=42),
    "Random forest": RandomForestClassifier(random_state=42, n_jobs=-1),
    "XGBoost": XGBClassifier(random_state=42),
    "HistGradientBoosting": HistGradientBoostingClassifier(random_state=42),
}


def evaluate():
    X_train, y_train = load("train.csv")
    X_test, y_test = load("test.csv")
    folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    rows = []
    for name, estimator in MODELS.items():
        pipeline = make_pipeline(estimator)
        cv = cross_val_score(pipeline, X_train, y_train, cv=folds, scoring="roc_auc")
        pipeline.fit(X_train, y_train)
        predicted = pipeline.predict(X_test)
        rows.append(
            {
                "Model": name,
                "CV ROC AUC": cv.mean(),
                "Test accuracy": accuracy_score(y_test, predicted),
                "Test F1": f1_score(y_test, predicted),
                "Test ROC AUC": roc_auc_score(y_test, pipeline.predict_proba(X_test)[:, 1]),
            }
        )
    return pd.DataFrame(rows).set_index("Model")


if __name__ == "__main__":
    print(evaluate().round(4).to_string())
