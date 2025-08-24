# Complete RoBERTa Fine-tuning for Intent Classification

import pandas as pd
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification,
    TrainingArguments, 
    Trainer,
    pipeline
)
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import numpy as np

# Check if GPU is available
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Using device: {device}")

class IntentDataset(Dataset):
    def __init__(self, texts, labels, tokenizer, max_length=128):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = str(self.texts[idx])
        label = self.labels[idx]
        
        # Tokenize the text
        encoding = self.tokenizer(
            text,
            truncation=True,
            padding='max_length',
            max_length=self.max_length,
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': torch.tensor(label, dtype=torch.long)
        }

def compute_metrics(eval_pred):
    predictions, labels = eval_pred
    predictions = np.argmax(predictions, axis=1)
    return {
        'accuracy': accuracy_score(labels, predictions)
    }

def fine_tune_roberta():
    print("🚀 Starting RoBERTa Fine-tuning...")
    
    # Load training data
    try:
        df = pd.read_csv('intent_training_data.csv')
        print(f"✅ Loaded {len(df)} training samples")
    except FileNotFoundError:
        print("❌ Training data file not found. Run the data preparation script first!")
        return
    
    # Split data
    train_texts, val_texts, train_labels, val_labels = train_test_split(
        df['text'].tolist(),
        df['label'].tolist(),
        test_size=0.2,
        random_state=42,
        stratify=df['label']
    )
    
    print(f"📊 Train samples: {len(train_texts)}, Validation samples: {len(val_texts)}")
    
    # Initialize tokenizer and model
    model_name = "roberta-base"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSequenceClassification.from_pretrained(
        model_name, 
        num_labels=4,
        problem_type="single_label_classification"
    )
    
    # Create datasets
    train_dataset = IntentDataset(train_texts, train_labels, tokenizer)
    val_dataset = IntentDataset(val_texts, val_labels, tokenizer)
    
    # Training arguments
    training_args = TrainingArguments(
        output_dir='./roberta_intent_model',          # output directory
        num_train_epochs=3,                           # number of training epochs
        per_device_train_batch_size=16,               # batch size for training
        per_device_eval_batch_size=64,                # batch size for evaluation
        warmup_steps=100,                             # number of warmup steps
        weight_decay=0.01,                            # strength of weight decay
        logging_dir='./logs',                         # directory for storing logs
        logging_steps=10,
        evaluation_strategy="epoch",                  # evaluate each epoch
        save_strategy="epoch",                        # save model each epoch
        load_best_model_at_end=True,                 # load best model at end
        metric_for_best_model="accuracy",            # metric to optimize
        greater_is_better=True,                      # higher accuracy is better
        save_total_limit=2,                          # only save 2 best models
        seed=42,
        fp16=torch.cuda.is_available(),              # use mixed precision if GPU available
    )
    
    # Initialize trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        compute_metrics=compute_metrics,
    )
    
    print("🏋️ Starting training...")
    
    # Train the model
    trainer.train()
    
    # Evaluate
    print("📈 Evaluating model...")
    eval_results = trainer.evaluate()
    print(f"✅ Final Accuracy: {eval_results['eval_accuracy']:.4f}")
    
    # Save the model
    model.save_pretrained('./fine_tuned_roberta_intent')
    tokenizer.save_pretrained('./fine_tuned_roberta_intent')
    
    print("💾 Model saved to './fine_tuned_roberta_intent'")
    
    # Test the model
    test_model()

def test_model():
    print("\n🧪 Testing the fine-tuned model...")
    
    # Load the fine-tuned model
    tokenizer = AutoTokenizer.from_pretrained('./fine_tuned_roberta_intent')
    model = AutoModelForSequenceClassification.from_pretrained('./fine_tuned_roberta_intent')
    
    # Create pipeline
    classifier = pipeline("text-classification", model=model, tokenizer=tokenizer)
    
    # Label mapping
    label_map = {
        "LABEL_0": "Chit Chat",
        "LABEL_1": "Journey Planner", 
        "LABEL_2": "Mode of Transport",
        "LABEL_3": "Amenities"
    }
    
    # Test samples
    test_samples = [
        "Hello, how are you?",
        "I want to go from Delhi to Mumbai",
        "Should I take metro or bus?",
        "Is there wheelchair access at the station?",
        "Good morning!",
        "Route from airport to hotel",
        "What transport options do I have?",
        "Are there any washrooms available?"
    ]
    
    print("\n📋 Test Results:")
    print("-" * 50)
    
    for sample in test_samples:
        result = classifier(sample)[0]
        intent = label_map.get(result['label'], result['label'])
        confidence = round(result['score'], 3)
        print(f"Input: '{sample}'")
        print(f"Intent: {intent} (Confidence: {confidence})\n")

if __name__ == "__main__":
    fine_tune_roberta()