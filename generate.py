import torch
import importlib

try:
    transformers = importlib.import_module("transformers")
except ModuleNotFoundError as exc:
    if exc.name != "transformers":
        raise
    raise SystemExit(
        "Missing dependency: run 'python -m pip install transformers' "
        "in the active Python environment."
    ) from exc

AutoTokenizer = transformers.AutoTokenizer
AutoModelForCausalLM = transformers.AutoModelForCausalLM

print("Loading GPT-2 model...")

model_path = "./model"

tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForCausalLM.from_pretrained(model_path)

device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)

prompt = input("Enter your prompt: ")

inputs = tokenizer(prompt, return_tensors="pt").to(device)

outputs = model.generate(
    **inputs,
    max_new_tokens=100,
    temperature=0.8,
    do_sample=True,
    top_k=50,
    top_p=0.95,
    pad_token_id=tokenizer.eos_token_id
)

result = tokenizer.decode(
    outputs[0],
    skip_special_tokens=True
)

print("\nGenerated Text:")
print(result)

import os
os.makedirs("outputs", exist_ok=True)

with open("outputs/generated_text.txt", "w", encoding="utf-8") as f:
    f.write(result)

print("\nText saved successfully!")