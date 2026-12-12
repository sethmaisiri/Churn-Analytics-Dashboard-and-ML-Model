# Churn Analytics Dashboard and ML Model

End-to-end customer churn project: SQL data cleaning and views, Power BI dashboards and a Python Random Forest model that predicts which new customers are likely to leave.

## Dashboard preview

### Summary page
![Summary page](images/summary_page.png)

### Churn Prediction page
![Churn Prediction page](images/churn_prediction_page.png)

### Churn reason tooltip
![Churn reason tooltip](images/churn_reason_tooltip.png)

**Navigation:** the black **Summary** and **Churn Prediction** rectangles in the top-right corner of each page are page-navigation buttons. Click one to jump to that page.

## Key results
| Metric | Value |
|---|---|
| Total customers | 6,418 |
| Churned customers | 1,732 |
| Churn rate | 27.0% |
| New joiners scored | 411 |
| Model accuracy (hold-out 20%) | ~85% |
| Churn recall / precision | 0.65 / 0.82 |
| New joiners flagged as likely churners | 375 |

## Project flow
1. **SQL Server** - explore the raw table, check nulls, replace missing values and load a clean `prod_Churn` table, then create two views: `vw_ChurnData` (Churned / Stayed) and `vw_JoinData` (Joined).
2. **Python** - label-encode the categorical fields, train a Random Forest on `vw_ChurnData`, then predict churn for the customers in `vw_JoinData` and save them to `Predictions.csv`.
3. **Power BI** - a Summary page (demographics, contract, payment method, services, churn reasons) and a Churn Prediction page showing the predicted churners. The black page buttons (Summary / Churn Prediction) are clickable navigation buttons.

## Repository structure
```
sql/       01_exploratory_analysis.sql, 02_null_check.sql,
           03_clean_and_load_prod_churn.sql, 04_create_views.sql
python/    churn_model.py
powerbi/   churn_analysis.pbix
images/    dashboard screenshots
data/      Customer_Data.csv, Prediction_Data.xlsx, Predictions.csv
```

## How to run
1. Run the SQL scripts in order in SQL Server to create `prod_Churn`, `vw_ChurnData` and `vw_JoinData`.
2. Export the two views to `Prediction_Data.xlsx` (sheets `vw_ChurnData` and `vw_JoinData`).
3. Update the file paths at the top (the Excel file is in `data/`) of `python/churn_model.py`, then run it:
   ```
   pip install pandas numpy matplotlib seaborn scikit-learn joblib openpyxl
   python python/churn_model.py
   ```
4. Open `powerbi/churn_analysis.pbix` and refresh the data sources.

## Notes
- The model catches about 65% of customers who really churn, so some churners are missed.
- Results can differ by a few customers between scikit-learn versions.
- `Customer_Data.csv` is the raw data, `Prediction_Data.xlsx` holds the two views used by the model, and `Predictions.csv` is the model output (customers predicted to churn).

## Tools
SQL Server, Python (pandas, scikit-learn), Power BI, DAX, Power Query
