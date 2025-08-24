import pandas as pd
import torch
from transformers import BertTokenizer, BertForSequenceClassification, Trainer, TrainingArguments
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
import numpy as np
import evaluate 

# ========== Load Datasets ==========
journey_df = pd.read_csv("journey_planner.csv")
mode_df = pd.read_csv("mode_of_transport.csv")
amenities_df = pd.read_csv("amenities.csv")
chitchat_df = pd.read_csv("chitchat.csv")
df = pd.read_csv("chatbot_data.csv")  # base training data with text + intent

df = df[["text", "intent"]].fillna("")

# ========== Label Encoding ==========
le = LabelEncoder()
df["label"] = le.fit_transform(df["intent"])
label_map = dict(zip(le.classes_, le.transform(le.classes_)))

# ========== Tokenization ==========
train_texts, val_texts, train_labels, val_labels = train_test_split(
    df["text"].tolist(), df["label"].tolist(), test_size=0.2, random_state=42
)

tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
train_encodings = tokenizer(train_texts, truncation=True, padding=True)
val_encodings = tokenizer(val_texts, truncation=True, padding=True)

class IntentDataset(torch.utils.data.Dataset):
    def __init__(self, encodings, labels):
        self.encodings = encodings
        self.labels = labels
    def __getitem__(self, idx):
        return {key: torch.tensor(val[idx]) for key, val in self.encodings.items()} | {"labels": torch.tensor(self.labels[idx])}
    def __len__(self):
        return len(self.labels)

train_dataset = IntentDataset(train_encodings, train_labels)
val_dataset = IntentDataset(val_encodings, val_labels)

# ========== Load Model ==========
model = BertForSequenceClassification.from_pretrained("bert-base-uncased", num_labels=len(label_map))

metric = evaluate.load("accuracy")
def compute_metrics(pred):
    labels = pred.label_ids
    preds = np.argmax(pred.predictions, axis=1)
    return metric.compute(predictions=preds, references=labels)

training_args = TrainingArguments(
    output_dir="./results",
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    num_train_epochs=3,
    evaluation_strategy="epoch",
    save_strategy="no",
    logging_strategy="epoch"
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=val_dataset,
    compute_metrics=compute_metrics
)

trainer.train()

# ========== Save Trained Model ==========
model.save_pretrained("bert_intent_model")
tokenizer.save_pretrained("bert_intent_model")

# ========== Inference Functions ==========
def predict_intent(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)
    outputs = model(**inputs)
    probs = torch.nn.functional.softmax(outputs.logits, dim=1)
    pred = torch.argmax(probs)
    return le.inverse_transform([pred.item()])[0]

def find_route(source, destination):
    match = journey_df[
        (journey_df["source"].str.lower() == source.lower()) &
        (journey_df["destination"].str.lower() == destination.lower())
    ]
    if not match.empty:
        return match.iloc[0]["route"]
    return "Sorry, I couldn't find a route for that journey."

def find_mode(source, destination):
    match = mode_df[
        (mode_df["source"].str.lower() == source.lower()) &
        (mode_df["destination"].str.lower() == destination.lower())
    ]
    if not match.empty:
        return match.iloc[0]["mode"]
    return "unspecified"

def get_amenities(station):
    row = amenities_df[amenities_df["station"].str.lower() == station.lower()]
    if not row.empty:
        row = row.iloc[0]
        return f"Station '{station}' Amenities:\n🧻 Washroom: {row['washroom']}, 🧑‍🦽 Wheelchair: {row['wheelchair']}, 💧 Drinking Water: {row['drinking_water']}"
    else:
        return "No amenities information found for this station."

def is_chitchat(text):
    text_lower = text.lower()
    return any(text_lower == ex.lower() for ex in chitchat_df["text"].tolist())

# ========== Start Chatbot ==========
print("\n🤖 Welcome to DMRC Saathi! Type 'exit' to quit.\n")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Thank you! Have a safe journey. 🙏")
        break

    # 1. Check if it's chitchat
    if is_chitchat(user_input):
        print("Bot: Hello! How can I help you with your metro journey today? 🚇")
        continue

    # 2. Predict intent
    intent = predict_intent(user_input)

    if intent == "journey":
        # Try to extract source and destination
        found = False
        for _, row in journey_df.iterrows():
            if row["source"].lower() in user_input.lower() and row["destination"].lower() in user_input.lower():
                src = row["source"]
                dest = row["destination"]
                route = find_route(src, dest)
                mode = find_mode(src, dest)
                print(f"Bot: Intent: journey\nFrom: {src} ➡️ To: {dest}\nMode: {mode}\n🗺️ Route: {route}")
                found = True
                break
        if not found:
            print("Bot: Please mention both source and destination station clearly.")
    elif intent == "accessibility":
        found = False
        for station in amenities_df["station"]:
            if station.lower() in user_input.lower():
                print("Bot:", get_amenities(station))
                found = True
                break
        if not found:
            print("Bot: Please mention the station name to check amenities.")
    else:
        print(f"Bot: Intent detected as '{intent}', but I need more details to help you.")
