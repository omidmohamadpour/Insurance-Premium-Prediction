from fastapi import FastAPI
from fastapi.responses import JSONResponse
import pandas as pd
from schema.user_input import UserInput
from schema.prediction_response import PredictionResponce
from Model.predict import predict_output, model, MODEL_VERSION


app = FastAPI()


#human readable
# create home endpoint
@app.get('/')
def home():
    return {'message': 'Insurance Premium Prediction API'}


#machine readable for AWS platforms
@app.get('/health')
def health_check():
    return {
        'status': 'OK',
        'version': MODEL_VERSION,
        'model_loaded': model is not None
    }


#create the roof (http method post)
@app.post('/predict', responce_model=PredictionResponce)
def predict_premium(data: UserInput):

    # We make a row of the input as a dataframe _ it row pass through ML Model
    user_input = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }


    try:

        prediction = predict_output(user_input)

        return JSONResponse(status_code=200, content={'Response': prediction})

    except Exception as e:

        return JSONResponse(status_code=500, content = str(e))