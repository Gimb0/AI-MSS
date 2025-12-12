from transformers import AutoTokenizer, AutoModel
from optimum.onnxruntime import ORTModelForFeatureExtraction

model_id = "sentence-transformers/all-MiniLM-L6-v2"
onnx_model = ORTModelForFeatureExtraction.from_pretrained(model_id, export=True)
onnx_model.save_pretrained("onnx-model")