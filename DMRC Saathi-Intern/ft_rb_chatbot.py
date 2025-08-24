# Fine-Tuning RoBERTa for Intent Classification (4 Classes)

from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments
from datasets import load_dataset, Dataset
from sklearn.preprocessing import LabelEncoder
import pandas as pd
import torch

# Load and prepare data
file_path = "intents.csv"  # Make sure this file exists in your working directory
df = pd.read_csv(file_path)

# Encode labels
le = LabelEncoder()
df['label_encoded'] = le.fit_transform(df['label'])

# Convert to Hugging Face Dataset
dataset = Dataset.from_pandas(df[['text', 'label_encoded']])
dataset = dataset.train_test_split(test_size=0.2)

# Load tokenizer and model
model_name = "roberta-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=4)

# Tokenization
def tokenize(batch):
    return tokenizer(batch["text"], padding=True, truncation=True)

dataset = dataset.map(tokenize, batched=True)

# Training args
training_args = TrainingArguments(
    output_dir="roberta-intent-model",
    evaluation_strategy="epoch",
    learning_rate=2e-5,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    num_train_epochs=5,
    weight_decay=0.01,
    save_total_limit=1,
    logging_dir="logs",
    logging_steps=10,
    save_strategy="epoch"
)

# Define Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=dataset["train"],
    eval_dataset=dataset["test"]
)

# Train the model
trainer.train()

# Save model and label encoder
model.save_pretrained("roberta-intent-model")
tokenizer.save_pretrained("roberta-intent-model")
import pickle
with open("roberta-intent-model/label_encoder.pkl", "wb") as f:
    pickle.dump(le, f)

print("\n✅ Fine-tuning complete. Model saved in 'roberta-intent-model/'")
