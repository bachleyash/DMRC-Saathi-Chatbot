# Install dependencies (first time only)
# pip install transformers torch

from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
import torch
import re

# --- Load DistilBERT model and tokenizer ---
model_name = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=4)
clf_pipeline = pipeline("text-classification", model=model, tokenizer=tokenizer)

# --- Label Map ---
label_map = {
    "LABEL_0": "Chit Chat",
    "LABEL_1": "Journey Planner",
    "LABEL_2": "Mode of Transport",
    "LABEL_3": "Amenities"
}

# --- Helper Functions ---
def classify_intent(text):
    result = clf_pipeline(text, truncation=True)[0]
    label = label_map.get(result["label"], result["label"])
    score = round(result["score"], 2)
    return label, score

def extract_source_destination(text):
    text = text.lower()
    match = re.search(r'go to (.*?) from (.*)', text)
    if match:
        destination = match.group(1).strip().title()
        source = match.group(2).strip().title()
        return source, destination
    return None, None

def respond_to_chitchat():
    return "Hello! How can I assist you today?"

def ask_mode_of_transport():
    return "How would you like to travel? (Metro / Bus / Both)"

def handle_amenities_query(text):
    text = text.lower()
    if "wheelchair" in text or "can't walk" in text or "cannot walk" in text:
        return "Yes, this station has wheelchair access."
    elif "washroom" in text:
        return "There are 2 washrooms at this station."
    elif "parking" in text:
        return "Yes, parking is available at this station."
    elif "drinking water" in text:
        return "Yes, drinking water is available at all platforms."
    else:
        return "Could you please clarify the amenity you're looking for?"

# --- Chatbot Loop ---
print("Welcome to the Metro Chatbot! Type 'exit' to quit.")

waiting_for_mode = False
pending_source = None
pending_destination = None

while True:
    user_input = input("\n🧍 You: ")
    if user_input.lower() == "exit":
        print("\n🤖 Bot: Goodbye!")
        break

    if waiting_for_mode:
        mode = user_input.lower()
        if mode == "metro":
            print(f"🤖 Bot: Take the metro from {pending_source} to {pending_destination}. Estimated time: 25 minutes.")
        elif mode == "bus":
            print(f"🤖 Bot: Take the bus from {pending_source} to {pending_destination}. It may take around 45 minutes depending on traffic.")
        elif mode == "both":
            print(f"🤖 Bot: Start with a metro from {pending_source} to halfway, then take a bus to reach {pending_destination}.")
        else:
            print("🤖 Bot: Please choose either Metro, Bus, or Both.")
        waiting_for_mode = False
        continue

    # --- Intent Classification ---
    intent, confidence = classify_intent(user_input)
    print(f"🤖 Bot (Intent: {intent}, Confidence: {confidence})")

    # --- Handle Based on Intent ---
    if intent == "Chit Chat":
        print("🤖 Bot:", respond_to_chitchat())
    elif intent == "Journey Planner":
        source, destination = extract_source_destination(user_input)
        if source and destination:
            print(f"🤖 Bot: Got it! You want to travel from {source} to {destination}.")
            print("🤖 Bot:", ask_mode_of_transport())
            waiting_for_mode = True
            pending_source = source
            pending_destination = destination
        else:
            print("🤖 Bot: Please mention the source and destination clearly, like 'go to Rajiv Chowk from IIT'.")
    elif intent == "Mode of Transport":
        print("🤖 Bot:", ask_mode_of_transport())
    elif intent == "Amenities":
        print("🤖 Bot:", handle_amenities_query(user_input))
    else:
        print("🤖 Bot: I'm not sure how to handle that yet. Please try again.")