from fastapi import FastAPI
from pydantic import BaseModel
import onnxruntime as ort
from transformers import AutoTokenizer


tokenizer = AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")
session = ort.InferenceSession("../onnx-models/model.onnx")

app = FastAPI()

class Predict(BaseModel):
    text: str

@app.post("/predict")
async def predict(data: Predict):
    inputs = tokenizer(data.text, return_tensors="np")
    outputs = session.run(None, dict(inputs))
    return {"embedding": outputs[0][0].tolist()}
