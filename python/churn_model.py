import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder
import joblib
file_path = r"C:\Users\sirib\OneDrive\Documents\Projects\churn analysis\Prediction_Data.xlsx"
out_csv = r"C:\Users\sirib\OneDrive\Documents\Projects\churn analysis\Predictions.csv"

# ---------- TRAINING DATA ----------
data = pd.read_excel(file_path, sheet_name='vw_ChurnData')
print(data.head())

data = data.drop(['Customer_ID', 'Churn_Category', 'Churn_Reason'], axis=1)

columns_to_encode = [
    'Gender', 'Married', 'State', 'Value_Deal', 'Phone_Service', 'Multiple_Lines',
    'Internet_Service', 'Internet_Type', 'Online_Security', 'Online_Backup',
    'Device_Protection_Plan', 'Premium_Support', 'Streaming_TV', 'Streaming_Movies',
    'Streaming_Music', 'Unlimited_Data', 'Contract', 'Paperless_Billing',
    'Payment_Method'
]

label_encoders = {}
for column in columns_to_encode:
    label_encoders[column] = LabelEncoder()
    data[column] = label_encoders[column].fit_transform(data[column])

data['Customer_Status'] = data['Customer_Status'].map({'Stayed': 0, 'Churned': 1})

X = data.drop('Customer_Status', axis=1)
y = data['Customer_Status']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ---------- TRAIN THE MODEL ----------
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

y_pred = rf_model.predict(X_test)
print("\nConfusion matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification report:\n", classification_report(y_test, y_pred))

# ---------- PREDICT ON NEW JOINERS ----------
new_data = pd.read_excel(file_path, sheet_name='vw_JoinData')
print(new_data.head())

original_data = new_data.copy()
new_data = new_data.drop(['Customer_ID', 'Customer_Status', 'Churn_Category', 'Churn_Reason'], axis=1)

for column in new_data.select_dtypes(include=['object']).columns:
    new_data[column] = label_encoders[column].transform(new_data[column])

new_data = new_data[X_train.columns]   # same column order as training
original_data['Customer_Status_Predicted'] = rf_model.predict(new_data)
original_data = original_data[original_data['Customer_Status_Predicted'] == 1]

original_data.to_csv(out_csv, index=False)
print("\nPredicted churners:", len(original_data))
