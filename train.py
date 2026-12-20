from importlib import import_module

try:
    torch = import_module("torch")
except ImportError as exc:
    raise ImportError(
        "PyTorch is required to train this model. Install it in the active "
        "Python environment (see https://pytorch.org/get-started/locally/)."
    ) from exc
Dataset = import_module("torch.utils.data").Dataset
try:
    transformers = import_module("transformers")
except ImportError as exc:
    raise ImportError(
        "The Transformers library is required to train this model. "
        "Install it with 'pip install transformers'."
    ) from exc

AutoTokenizer = transformers.AutoTokenizer
AutoModelForCausalLM = transformers.AutoModelForCausalLM
Trainer = transformers.Trainer
TrainingArguments = transformers.TrainingArguments
DataCollatorForLanguageModeling = transformers.DataCollatorForLanguageModeling

print("Loading GPT-2 model...")

model_name = "openai-community/gpt2"

tokenizer = AutoTokenizer.from_pretrained(model_name)
tokenizer.add_special_tokens({"pad_token": "[PAD]"})

model = AutoModelForCausalLM.from_pretrained(model_name)
model.resize_token_embeddings(len(tokenizer))
model.config.pad_token_id = tokenizer.pad_token_id

print("Loading dataset...")

with open("dataset.txt", "r", encoding="utf-8") as file:
    text = file.read()

examples = [
    line.strip()
    for line in text.splitlines()
    if line.strip()
]

if not examples:
    raise ValueError("dataset.txt contains no non-empty training examples.")

# FIX 1: append EOS so the model learns where each example ends
examples = [example + tokenizer.eos_token for example in examples]

print("Preparing dataset...")


class TextDataset(Dataset):
    def __init__(self, encodings):
        self.encodings = encodings

    def __len__(self):
        return len(self.encodings["input_ids"])

    def __getitem__(self, index):
        return {
            key: torch.tensor(values[index])
            for key, values in self.encodings.items()
        }


# FIX 2: corrected indentation of this call
tokenized_examples = tokenizer(
    examples,
    truncation=True,
    padding="max_length",
    max_length=64,
)


tokenized_dataset = TextDataset(tokenized_examples)

training_args = TrainingArguments(
    output_dir="./model",
    num_train_epochs=2,
    per_device_train_batch_size=1,
    save_strategy="epoch",
    logging_steps=1,
    report_to="none",
    use_cpu=not torch.cuda.is_available(),
)

data_collator = DataCollatorForLanguageModeling(
    tokenizer=tokenizer,
    mlm=False,
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
    data_collator=data_collator,
)

print("Starting GPT-2 training...")

trainer.train()

trainer.save_model("./model")
tokenizer.save_pretrained("./model")

print("GPT-2 training completed successfully!")
print("Model saved inside model folder!")