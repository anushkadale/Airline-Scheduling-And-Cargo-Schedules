import numpy as np
from sklearn.linear_model import LinearRegression
import joblib
import os


distance = np.random.randint(200, 9000, 500)
demand = np.random.randint(10, 500, 500)

cargo = distance * 0.4 + demand * 3

X = np.column_stack((distance, demand))

model = LinearRegression()

model.fit(X, cargo)

os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/cargo_model.pkl")

print("Model saved successfully")