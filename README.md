# Airline Passenger Satisfaction

Predicts whether an airline passenger is satisfied from a passenger survey, and shows which factors go with satisfaction. It includes a Streamlit app, a model comparison and two notebooks.

## Data

These are the following features information about the passengers of an airline:

- `Gender`: male or female
- `Customer type`: regular or non-regular airline customer
- `Age`: the actual age of the passenger
- `Type of travel`: the purpose of the passenger's flight (personal or business travel)
- `Class`: business, economy, economy plus
- `Flight distance`:The flight distance of this journey(km)
- `Inflight wifi service`: satisfaction level with Wi-Fi service on board (0: not rated; 1-5)
- `Departure/Arrival time convenient`: departure/arrival time satisfaction level (0: not rated; 1-5)
- `Ease of Online booking`: online booking satisfaction rate (0: not rated; 1-5)
- `Gate location`: level of satisfaction with the gate location (0: not rated; 1-5)
- `Food and drink`: food and drink satisfaction level (0: not rated; 1-5)
- `Online boarding`: satisfaction level with online boarding (0: not rated; 1-5)
- `Seat comfort`: seat satisfaction level (0: not rated; 1-5)
- `Inflight entertainment`: satisfaction with inflight entertainment (0: not rated; 1-5)
- `On-board service`: level of satisfaction with on-board service (0: not rated; 1-5)
- `Leg room service`: level of satisfaction with leg room service (0: not rated; 1-5)
- `Baggage handling`: level of satisfaction with baggage handling (0: not rated; 1-5)
- `Checkin service`: level of satisfaction with checkin service (0: not rated; 1-5)
- `Inflight service`: level of satisfaction with inflight service (0: not rated; 1-5)
- `Cleanliness`: level of satisfaction with cleanliness (0: not rated; 1-5)
- `Departure delay` in minutes
- `Arrival delay` in minutes

It is necessary to predict which of the two levels of satisfaction with the airline the passenger belongs to:

    Satisfaction
    Neutral or dissatisfied

## The app

`app.py` has two tabs:

- **Predict:** enter a passenger's details and service ratings to get the predicted class and the probability of being satisfied.
- **About the model:** test scores and the features the model relies on most.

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

## Plots

<img src="plots/gender_satisfaction.png" alt="gender by satisfaction">

<img src="plots/age_satisfaction.png" alt="age by satisfaction">

<img src="plots/wifi_satisfaction.png" alt="wifi by satisfaction">

<img src="plots/seat_comfort_satisfaction.png" alt="seat comfort by satisfaction">

<img src="plots/type_travel_satisfaction.png" alt="type travel by satisfaction">

<img src="plots/cleanliness_satisfaction.png" alt="cleanliness by satisfaction">

<img src="plots/food_drink_satisfaction.png" alt="food drink by satisfaction">
