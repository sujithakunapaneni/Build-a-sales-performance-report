# Week 05: Sales Performance Report

## Files
- `generate_data.py`: creates `Sales.csv` (60 synthetic rows) and `Products.csv` (product dimension, joined on `product_id`)
- `data.py`: loading, validation and join
- `report.py`: builds `Retail_Report.html` (local Python alternative to Power BI)
- `predict.py`: regression experiment
- `test_project.py`: boundary tests
- `outputs/`: recorded run and test logs

## Run
Needs Python 3.8+ only. No packages, paid services or commercial data.

    python generate_data.py
    python report.py        # then open Retail_Report.html in a browser
    python predict.py
    python -m unittest -v

## Observations
- Total observed revenue: INR 196154.14 from 60 sales.
- Split: time-ordered 80/20 (48 train, 12 test).
- Test MAE: regression 1.78 units, mean baseline 2.12 units.

## Limitations
- The data is synthetic and the price-to-quantity relationship was built into the generator, so the regression result says nothing about real customers.
- The test set has only 12 rows, so the error values are unstable.
- The model uses one feature and ignores region and season.
- Predictions are kept out of the report, which shows observed data only.
