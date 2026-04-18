import numpy as np
import joblib


class CargoPredictor:

    def __init__(self):

        self.model = joblib.load("models/cargo_model.pkl")

    def predict(self, distance, demand):

        features = np.array([[distance, demand]])

        return self.model.predict(features)[0]