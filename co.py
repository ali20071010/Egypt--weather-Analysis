from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

df = pd.read_csv("Egypt_Weather_2000_2025.csv")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/weather/{Governorate}/{Year}")
def get_governorate(Governorate: str, Year: int):
    result = df[(df["Governorate"] == Governorate) & (df["Year"] == Year)]
    if result.empty:
        return {"message": "Data not found"}
    return {
        "governorate": Governorate,
        "year": Year,
        "average_temperature": result["Temperature"].mean(),
        "average_rainfall": result["Rainfall"].mean(),
        "average_humidity": result["Humidity"].mean(),
    }
