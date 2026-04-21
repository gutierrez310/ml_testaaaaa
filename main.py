# CODIGO SUYOOOOO

from fastapi import FastAPI
# from huggingface_hub import hf_hub_download
# import joblib
# import numpy as np

app = FastAPI()

# my_repo_id = "hf_id/my_first_hf_model"
# file = "model.joblib"
# import os
# model_path = os.getcwd()
# model = joblib.load(model_path)
# model.load()

@app.get("/")
def print_HW():
    return {"message": "Hello World"}

# @app.post("/predict")
# def predict(data: list):
#     """
#     Documentacion: data es una lista
#     """
#     prediction = model.predict(np.arrya(data))
#     return {"my_pred": list(prediction)}