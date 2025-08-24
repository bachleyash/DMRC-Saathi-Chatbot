# Fine-tune BERT on intent classification
# Run: python bert_finetuning.py

from transformers import BertTokenizer, BertForSequenceClassification, Trainer, TrainingArguments
from datasets import load_dataset, Dataset
import pandas as pd
import torch
import os

# 1. Load your CSV data
df = pd.read_csv("intent_training_data.csv")  # Must have 'text' and 'label' columns

# 2. Convert to Hugging Face Dataset
dataset = Dataset.from_pandas(df)

# 3. Load tokenizer & model
model_name = "bert-base-uncased"
tokenizer = BertTokenizer.from_pretrained(model_name)
model = BertForSequenceClassification.from_pretrained(model_name, num_labels=4)

# 4. Tokenization function
def tokenize(example):
    return tokenizer(example["text"], padding="max_length", truncation=True)

dataset = dataset.map(tokenize)

# 5. Train/validation split
dataset = dataset.train_test_split(test_size=0.2)
train_data = dataset["train"]
val_data = dataset["test"]

# 6. Training arguments
training_args = TrainingArguments(
    output_dir="./bert_results",
    evaluation_strategy="epoch",
    save_strategy="epoch",
    logging_strategy="epoch",
    num_train_epochs=4,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    load_best_model_at_end=True,
    metric_for_best_model="eval_loss",
)

# 7. Define Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_data,
    eval_dataset=val_data,
)

# 8. Train the model
trainer.train()

# 9. Save the model
save_path = "./fine_tuned_bert_intent"
model.save_pretrained(save_path)
tokenizer.save_pretrained(save_path)

print("\n✅ BERT fine-tuning complete!")
print(f"📦 Model saved to: {save_path}")
