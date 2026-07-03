import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from xgboost import XGBClassifier
from sklearn.metrics import confusion_matrix, classification_report

df = pd.read_csv(r"C:\Users\kmall\Downloads\alzheimers_disease_data.csv")
df.drop(["PatientID", "DoctorInCharge"], axis=1, inplace=True)

X = df.drop("Diagnosis", axis=1)
y = df["Diagnosis"]

X_train_original, X_test_original, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train_original)
X_test = scaler.transform(X_test_original)

xgb_model = XGBClassifier(
    eval_metric='logloss',
    random_state=42
)

xgb_model.fit(X_train, y_train)

probs = xgb_model.predict_proba(X_test)[:, 1]
pred = (probs > 0.40).astype(int)

print(confusion_matrix(y_test, pred))
print(classification_report(y_test, pred))

pickle.dump(xgb_model, open("model.pkl", "wb"))
pickle.dump(scaler, open("scaler.pkl", "wb"))