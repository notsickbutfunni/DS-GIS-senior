# Module 2: Taxi trip time

**Status:** 🟡 In progress, December 2026 – March 2027

How long will a taxi trip in New York take, if you only know the two points and the start time?

## Data

[New York City Taxi Trip Duration](https://www.kaggle.com/c/nyc-taxi-trip-duration) from Kaggle: trips from January to June 2016 with pickup and drop-off points. The files are not in the repo. Download them and put `train.csv` and `test.csv` into `data/raw/nyc_trip_duration/`.

The models learn on January–May. Every row below is scored on the same June trips.

## Results

| Model | Mean error, s | Within 60 s | RMSLE |
|---|---|---|---|
| Median trip time | | | |
| Distance ÷ median speed for that hour | | | |
| LightGBM | | | |

<!-- Week 2: the Kaggle score. Week 4: one map, what the model can't do, how to run it. -->
