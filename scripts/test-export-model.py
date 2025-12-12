import onnxruntime as ort
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")
session = ort.InferenceSession("onnx-models/model.onnx")

text = "The quick brown fox jumps over the lazy dog."

inputs = dict(tokenizer(text, return_tensors="np"))
outputs = session.run(None, inputs)

print(outputs[0].shape)

print(outputs[0][:, 0, :])