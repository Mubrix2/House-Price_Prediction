from fastapi import FastAPI
from pydantic import BaseModel, Field, computed_field
from datetime import datetime
import pandas as pd
import pickle

app = FastAPI()


with open('xgbregress.pkl', 'rb') as f:
 model = pickle.load(f)

class UserInput(BaseModel):
 SqFt: int | float = Field(..., gt= 0)
 Year_Built: int = Field(..., gt= 0)

 @computed_field
 def House_Age(self) -> int:
  current_year = datetime.now().year
  return current_year - self.YearBuilt

 Type: int = Field(..., gt= 0, le=3)
 Garage: int = Field(..., ge=0, le=1)
 Lot_Area: int = Field(..., gt=0)
 Total_rooms: int = Field(..., gt=0)
 
 @computed_field
 def Lot_per_SqFt(self) -> float:
  return self.Lot_Area/self.SqFt
 
@app.post('/predict')
def predict_price(data: UserInput):

 input_df = pd.DataFrame([data.model_dump()])

 prediction = float(model.predict(input_df)[0])

 return {"Prediction": prediction}