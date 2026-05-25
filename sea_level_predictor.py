import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Leer los datos
    df = pd.read_csv("epa-sea-level.csv")

    # Crear scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    # Primera línea de regresión: desde 1880 hasta 2050
    res = linregress(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    years_extended = range(1880, 2051)
    sea_level_prediction = [
        res.slope * year + res.intercept for year in years_extended
    ]

    ax.plot(
        years_extended,
        sea_level_prediction
    )

    # Segunda línea de regresión: desde el año 2000 hasta 2050
    df_recent = df[df["Year"] >= 2000]

    res_recent = linregress(
        df_recent["Year"],
        df_recent["CSIRO Adjusted Sea Level"]
    )

    years_recent = range(2000, 2051)
    sea_level_prediction_recent = [
        res_recent.slope * year + res_recent.intercept for year in years_recent
    ]

    ax.plot(
        years_recent,
        sea_level_prediction_recent
    )

    # Títulos y etiquetas exigidas por freeCodeCamp
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    # Guardar imagen
    fig.savefig("sea_level_plot.png")

    return ax
