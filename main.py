from fastapi import FastAPI
from pydantic import BaseModel, Field, computed_field
from datetime import datetime
import pandas as pd
import pickle

app = FastAPI()


with open('xgbregress.pkl', 'rb') as f:
 model = pickle.load(f)

class UserInput(BaseModel):
  SqFt: float = Field(..., gt=0)
  Lot_Area: float = Field(..., gt=0)
  Year_Built: int = Field(..., gt=0)
  Type: int = Field(..., ge=0, le=3)
  Garage: int = Field(..., ge=0, le=1)
  Total_rooms: int = Field(..., gt=0)


@app.post('/predict')
def predict_price(data: UserInput):

 df = pd.DataFrame([data.model_dump()])

 current_year = datetime.now().year
 df['House_Age'] = current_year - df['Year_Built']
 df['Lot_Area_per_SqFt'] = df['Lot_Area'] / df['SqFt']

 final_df = df[["Year_Built", "Type", "Garage", "Total_rooms", "House_Age", "Lot_Area_per_SqFt"]]

 prediction = float(model.predict(final_df)[0])

 return {"Prediction": round(prediction, 2)}