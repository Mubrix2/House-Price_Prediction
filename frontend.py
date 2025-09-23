import streamlit as st
import requests
from datetime import datetime

API_URL = 'http://127.0.0.1:8000/predict'

st.title('House Price Prediction Model')
st.markdown('Fill in the following inputs')

SqFt = st.number_input('SqFt value', min_value=1.0)
Lot_Area = st.number_input('Lot Area', min_value=1.0)
Year_Built = st.number_input('Year Built', min_value=1880, max_value=datetime.now().year)

type_list = {'Bungalow': 1, 'House': 2, 'Flat': 3}
Type = st.selectbox('House Type', options=type_list.keys())
Type_value = type_list[Type]

garage_list = {"Yes": 1, "No": 0}
Garage = st.selectbox('Has Garage?', options=garage_list.keys())
Garage_value = garage_list[Garage]

total_room = st.number_input('No. of rooms', min_value=1)

if st.button('Predict'):
    data = {
        'SqFt': SqFt,
        'Lot_Area': Lot_Area,
        'Year_Built': Year_Built,
        'Type': Type_value,
        'Garage': Garage_value,
        "Total_rooms": total_room
    }
    try:
      response = requests.post(API_URL, json=data)

      if response.status_code == 200:
          result = response.json()
          st.success(f"The price is N{result['Prediction']}")
      else:
          st.error("Error: Could not get prediction from API")
    except requests.exceptions.ConnectionError:
     st.error('Ensure you are connected')