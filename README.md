# Airline Passenger Satisfaction

Predicts whether an airline passenger is satisfied from their survey answers, and shows which factors go with satisfaction.

- **Predict:** a Streamlit app that scores one passenger at a time.
- **Compare:** six classifiers and a baseline, scored on responses they never saw.
- **Explore:** what satisfied and dissatisfied passengers rate differently.

## Contents
- [At a glance](#at-a-glance)
- [The app](#the-app)
- [Results](#results)
- [What the data shows](#what-the-data-shows)
- [Run it](#run-it)
- [Deploy](#deploy)
- [Files](#files)
- [Limits](#limits)
- [Data](#data)
- [Plots](#plots)

## At a glance
| | |
| --- | --- |
| Stack | Python, Streamlit, pandas, scikit-learn (XGBoost for the comparison only) |
| Data | Airline passenger satisfaction survey: 103,904 training rows and 25,976 test rows |
| Model | Histogram gradient boosting: 96.3% test accuracy, 0.995 ROC AUC |
| Quality | Lint and an app test on every push (GitHub Actions) |

## The app

`app.py` has two tabs:

- **Predict:** enter a passenger's details and service ratings to get the predicted class and the probability of being satisfied.
- **About the model:** test scores and the features the model relies on most.

## Results

Models are trained on `train.csv` (103,904 rows) using all 22 features. `test.csv` (25,976 rows) is used only for scoring. The positive class is **satisfied**.

| Model | CV ROC AUC | Test accuracy | Test F1 | Test ROC AUC |
| :--- | ---: | ---: | ---: | ---: |
| Majority class baseline | 0.500 | 56.1% | 0.000 | 0.500 |
| Logistic regression | 0.927 | 87.2% | 0.851 | 0.926 |
| K-nearest neighbours | 0.970 | 92.9% | 0.917 | 0.972 |
| Decision tree | 0.945 | 94.8% | 0.941 | 0.947 |
| Random forest | 0.994 | 96.3% | 0.958 | 0.994 |
| XGBoost | 0.995 | 96.4% | 0.958 | 0.995 |
| **HistGradientBoosting** (used in the app) | 0.995 | 96.3% | 0.958 | 0.995 |

XGBoost and HistGradientBoosting are effectively tied. The app uses HistGradientBoosting because it ships with scikit-learn.

Earlier versions of this README reported about 79% accuracy. The notebook behind those figures used only the 4 categorical features, and scored the same rows it had trained on.

## What the data shows

Share of passengers in `train.csv` who are satisfied:

| Group | Satisfied |
| :--- | ---: |
| Business travel / personal travel | 58% / 10% |
| Business / Eco Plus / Eco class | 69% / 25% / 19% |
| Female / male | 43% / 44% |
| Wifi rated 1-3 / 4 / 5 | 25-33% / 60% / 99% |
| Seat comfort rated 1-3 / 4-5 | 21-22% / 56-65% |
| Cleanliness rated 1-2 / 3 / 4-5 | 20-21% / 43% / 54-61% |

A wifi rating of 0 (not rated) goes with 99.7% satisfaction, so 0 should not be read as a low score.

The model relies most on type of travel, inflight wifi service and customer type. These are associations in a survey, not proof of cause.

## Run it

Requires Python 3.12 or newer (tested on 3.13).

```bash
pip install -r requirements.txt
streamlit run app.py
```

To reproduce the model comparison and run the test:

```bash
pip install -r requirements-dev.txt
python evaluate.py
ruff check .
pytest -q
```

GitHub Actions runs the lint and the test on every push.

## Deploy

On [Streamlit Community Cloud](https://share.streamlit.io), sign in with GitHub, click **Create app**, and choose this repository, branch `main` and file `app.py`. Under **Advanced settings**, pick Python 3.12 or newer. Streamlit installs `requirements.txt` and reads the theme from `.streamlit/config.toml`.

## Files

| File | Purpose |
| :--- | :--- |
| `app.py` | Streamlit app |
| `model.py` | Data loading and model pipeline |
| `evaluate.py` | Model comparison |
| `test_app.py` | Smoke test for the app |
| `airline-passenger-satisfaction-ml-notebook.ipynb` | Model notebook |
| `airline-passenger-satisfaction-eda-notebook.ipynb` | Exploratory analysis and plots |

## Limits
- The findings are associations in survey answers. They do not show that changing a service would change satisfaction.
- The model treats a rating of 0 (not rated) as a number below 1.
- The app trains the model when it starts, so the first load is slower.
- The exploratory notebook reads `test.csv` as its training data and `train.csv` as its test data, so its plots describe the smaller file. The results and tables above do not.

## Data
The target is one of two classes: **satisfied**, or **neutral or dissatisfied**.

| Feature | Meaning |
| :--- | :--- |
| `Gender` | Female or male |
| `Customer Type` | Loyal or disloyal customer |
| `Age` | Age of the passenger |
| `Type of Travel` | Business or personal |
| `Class` | Business, Eco Plus or Eco |
| `Flight Distance` | Distance of the flight |
| `Departure Delay in Minutes`, `Arrival Delay in Minutes` | Delays |

Fourteen service ratings are scored 1-5, with 0 for not rated: inflight wifi service, departure/arrival time convenient, ease of online booking, gate location, food and drink, online boarding, seat comfort, inflight entertainment, on-board service, leg room service, baggage handling (1-5 only), check-in service, inflight service and cleanliness.

## Plots

<img src="plots/gender_satisfaction.png" alt="gender by satisfaction">

<img src="plots/age_satisfaction.png" alt="age by satisfaction">

<img src="plots/wifi_satisfaction.png" alt="wifi by satisfaction">

<img src="plots/seat_comfort_satisfaction.png" alt="seat comfort by satisfaction">

<img src="plots/type_travel_satisfaction.png" alt="type travel by satisfaction">

<img src="plots/cleanliness_satisfaction.png" alt="cleanliness by satisfaction">

<img src="plots/food_drink_satisfaction.png" alt="food drink by satisfaction">
