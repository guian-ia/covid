from fastapi import FastAPI
import joblib
import numpy as np

app = FastAPI(title='COVID Vaccine ML API')
model = joblib.load('models/model.pkl')

@app.get('/')
def home():
    return {'status': 'online'}

@app.get('/predict/{day}')
def predict(day: int):
    prediction = model.predict(np.array([[day]]))
    return {'day': day, 'prediction': float(prediction[0])}
