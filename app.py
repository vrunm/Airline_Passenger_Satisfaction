"""Streamlit app: predict whether an airline passenger is satisfied."""

import pandas as pd
import streamlit as st
from sklearn.inspection import permutation_importance
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score

from model import load, make_pipeline

RATINGS_WITHOUT_NA = {"Baggage handling"}  # the survey data only has 1-5 for this one


@st.cache_resource(show_spinner="Training the model...")
def fit():
    X_train, y_train = load("train.csv")
    X_test, y_test = load("test.csv")
    pipeline = make_pipeline().fit(X_train, y_train)
    predicted = pipeline.predict(X_test)
    scores = {
        "Accuracy": accuracy_score(y_test, predicted),
        "F1 (satisfied)": f1_score(y_test, predicted),
        "ROC AUC": roc_auc_score(y_test, pipeline.predict_proba(X_test)[:, 1]),
    }
    return pipeline, X_train, scores


@st.cache_data(show_spinner="Measuring feature importance...")
def importance():
    pipeline = fit()[0]
    X_test, y_test = load("test.csv")
    sample = X_test.sample(3000, random_state=0)
    result = permutation_importance(
        pipeline, sample, y_test.loc[sample.index], n_repeats=3, random_state=0
    )
    return pd.Series(result.importances_mean, index=X_test.columns).sort_values()


st.set_page_config(page_title="Airline Passenger Satisfaction", page_icon="✈️")
st.title("Airline passenger satisfaction")
pipeline, X_train, scores = fit()

predict_tab, model_tab = st.tabs(["Predict", "About the model"])

with predict_tab:
    ratings = [c for c in X_train.columns[X_train.columns.get_loc("Flight Distance") + 1 :]
               if "Delay" not in c]
    with st.form("passenger"):
        values = {}
        left, right = st.columns(2)
        for i, column in enumerate(["Gender", "Customer Type", "Type of Travel", "Class"]):
            options = sorted(X_train[column].unique())
            values[column] = (left, right)[i % 2].selectbox(column, options)
        values["Age"] = left.number_input("Age", 7, 85, 40)
        values["Flight Distance"] = right.number_input("Flight distance", 31, 4983, 843)
        values["Departure Delay in Minutes"] = left.number_input(
            "Departure delay (minutes)", 0, 1600, 0
        )
        values["Arrival Delay in Minutes"] = right.number_input(
            "Arrival delay (minutes)", 0, 1600, 0
        )
        st.subheader("Service ratings")
        left, right = st.columns(2)
        for i, column in enumerate(ratings):
            options = list(range(1 if column in RATINGS_WITHOUT_NA else 0, 6))
            values[column] = (left, right)[i % 2].select_slider(
                column,
                options,
                value=3,
                format_func=lambda v: "N/A" if v == 0 else str(v),
            )
        submitted = st.form_submit_button("Predict", type="primary")

    if submitted:
        row = pd.DataFrame([values])[X_train.columns]
        probability = pipeline.predict_proba(row)[0, 1]
        if probability >= 0.5:
            st.success("Predicted: **satisfied**")
        else:
            st.warning("Predicted: **neutral or dissatisfied**")
        st.metric("Estimated probability of being satisfied", f"{probability:.1%}")

with model_tab:
    st.write(
        "Histogram gradient boosting, trained on 103,904 survey responses and "
        "scored on 25,976 responses it never saw."
    )
    for box, (name, value) in zip(st.columns(3), scores.items()):
        box.metric(name, f"{value:.3f}")
    st.subheader("What the model relies on")
    st.caption(
        "Drop in test accuracy when one feature is shuffled. These are associations "
        "in the survey, not proof that changing a feature changes satisfaction."
    )
    st.bar_chart(importance(), horizontal=True, sort=False, height=600)
