import streamlit as st
import pandas as pd
import folium
import matplotlib.pyplot as plt
from streamlit_folium import st_folium

import sys
import os

df = pd.read_csv("data/airports.csv", header=None)
print(df.head())

sys.path.insert(0, os.path.abspath("."))

from route_optimizer import RouteOptimizer
from cargo_predictor import CargoPredictor


st.set_page_config(layout="wide")

st.title("✈ Airline Scheduling + Cargo Prediction AI")


optimizer = RouteOptimizer()
predictor = CargoPredictor()

airports = optimizer.airports

airport_codes = sorted(airports["City"].tolist())


source = st.selectbox("Select Source Airport", airport_codes)
destination = st.selectbox("Select Destination Airport", airport_codes)

if source != destination:
src, dst, distance = optimizer.get_route(source, destination)
st.write("Source:", source)
st.write("Destination:", destination)
st.write("Distance value:", distance)
st.success(f"Distance between airports: {round(distance,2)} km")

if st.button("Find Best Route"):

    route = optimizer.get_best_route(source, destination)

    st.success(f"Optimal Route: {' → '.join(route)}")

    route_data = airports[
        airports["City"].isin(route)
    ]

    first_point = route_data.iloc[0]

    flight_map = folium.Map(
        location=[
            first_point["Latitude"],
            first_point["Longitude"]
        ],
        zoom_start=4
    )

    coordinates = []

    for _, row in route_data.iterrows():

        coord = [row["Latitude"], row["Longitude"]]

        coordinates.append(coord)

        folium.Marker(
            coord,
            popup=row["Name"]
        ).add_to(flight_map)

    folium.PolyLine(
        coordinates,
        color="blue"
    ).add_to(flight_map)

    st_folium(flight_map)


st.header("Cargo Load Prediction")

distance = st.slider("Flight Distance (km)", 100, 12000)

demand = st.slider("Cargo Demand", 10, 500)


if st.button("Predict Cargo"):

    prediction = predictor.predict(distance, demand)

    st.success(f"Estimated Cargo Load: {prediction:.2f} kg")

    fig, ax = plt.subplots()

    ax.scatter(distance, prediction)

    ax.set_xlabel("Distance")

    ax.set_ylabel("Cargo Load")

    ax.set_title("Cargo Prediction Graph")

    st.pyplot(fig)