# Updated Metro Chatbot with Fine-tuned RoBERTa

from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
import re
import os

# --- Load Fine-tuned RoBERTa Model ---
model_path = "./fine_tuned_roberta_intent"

# Check if fine-tuned model exists
if os.path.exists(model_path):
    print("✅ Loading fine-tuned RoBERTa model...")
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForSequenceClassification.from_pretrained(model_path)
    clf_pipeline = pipeline("text-classification", model=model, tokenizer=tokenizer)
    print("🎯 Fine-tuned model loaded successfully!")
else:
    print("❌ Fine-tuned model not found. Please run the fine-tuning script first!")
    print("🔄 Using fallback rule-based classification...")
    clf_pipeline = None

# --- Label Map ---
label_map = {
    "LABEL_0": "Chit Chat",
    "LABEL_1": "Journey Planner",
    "LABEL_2": "Mode of Transport", 
    "LABEL_3": "Amenities"
}

# --- Helper Functions ---
def classify_intent(text):
    if clf_pipeline:
        # Use fine-tuned model
        result = clf_pipeline(text, truncation=True)[0]
        label = label_map.get(result["label"], result["label"])
        score = round(result["score"], 3)
        return label, score
    else:
        # Fallback rule-based classification
        return classify_intent_fallback(text)

def classify_intent_fallback(text):
    """Fallback rule-based classification if model not available"""
    text = text.lower()
    
    # Journey planning keywords
    journey_keywords = ['from', 'to', 'go to', 'travel', 'route', 'directions', 
                       'reach', 'path', 'way', 'journey', 'destination']
    
    # Transport mode keywords  
    transport_keywords = ['metro', 'bus', 'transport', 'commute', 'travel by',
                         'which transport', 'how to travel', 'mode', 'options']
    
    # Amenities keywords
    amenity_keywords = ['wheelchair', 'washroom', 'toilet', 'parking', 'water',
                       'elevator', 'lift', 'escalator', 'facilities', 'amenities']
    
    # Greeting/chitchat keywords
    chitchat_keywords = ['hello', 'hi', 'hey', 'good morning', 'thanks', 'bye',
                        'how are you', 'what\'s up', 'goodbye']
    
    if any(keyword in text for keyword in journey_keywords):
        return "Journey Planner", 0.90
    elif any(keyword in text for keyword in transport_keywords):
        return "Mode of Transport", 0.85
    elif any(keyword in text for keyword in amenity_keywords):
        return "Amenities", 0.85
    elif any(keyword in text for keyword in chitchat_keywords):
        return "Chit Chat", 0.80
    else:
        return "Chit Chat", 0.60

def extract_source_destination(text):
    """Extract source and destination from user input"""
    text = text.lower()
    
    # Pattern 1: "go to DESTINATION from SOURCE"
    match = re.search(r'go to (.*?) from (.*)', text)
    if match:
        destination = match.group(1).strip().title()
        source = match.group(2).strip().title()
        return source, destination
    
    # Pattern 2: "from SOURCE to DESTINATION"
    match2 = re.search(r'from (.*?) to (.*)', text)
    if match2:
        source = match2.group(1).strip().title()
        destination = match2.group(2).strip().title()
        return source, destination
    
    # Pattern 3: "travel SOURCE to DESTINATION"
    match3 = re.search(r'travel (.*?) to (.*)', text)
    if match3:
        source = match3.group(1).strip().title()
        destination = match3.group(2).strip().title()
        return source, destination
    
    return None, None

def respond_to_chitchat(text):
    """Generate appropriate chitchat responses"""
    text = text.lower()
    if any(greeting in text for greeting in ['hello', 'hi', 'hey']):
        return "Hello! I'm your metro assistant. How can I help you today?"
    elif any(thanks in text for thanks in ['thanks', 'thank you']):
        return "You're welcome! Is there anything else I can help you with?"
    elif any(bye in text for bye in ['bye', 'goodbye', 'see you']):
        return "Goodbye! Have a safe journey!"
    elif 'how are you' in text:
        return "I'm doing great! Ready to help you with your metro queries."
    else:
        return "Hello! How may I assist you with your metro journey today?"

def ask_mode_of_transport():
    return "How would you like to travel? Please choose:\n🚇 Metro\n🚌 Bus\n🚇🚌 Both"

def handle_amenities_query(text):
    """Handle queries about station amenities"""
    text = text.lower()
    
    if any(word in text for word in ['wheelchair', 'disabled', 'accessibility']):
        return "♿ Yes, this station has wheelchair accessibility with ramps and elevators."
    elif any(word in text for word in ['washroom', 'toilet', 'restroom']):
        return "🚻 This station has clean washroom facilities on the ground floor."
    elif any(word in text for word in ['parking', 'car park']):
        return "🅿️ Yes, parking is available with 100 car spaces and 200 bike spaces."
    elif any(word in text for word in ['water', 'drinking water']):
        return "💧 Drinking water is available at all platforms and waiting areas."
    elif any(word in text for word in ['elevator', 'lift']):
        return "🛗 Yes, elevators are available for easy access to all platforms."
    elif any(word in text for word in ['atm', 'cash']):
        return "🏧 ATM services are available near the main entrance."
    elif any(word in text for word in ['wifi', 'internet']):
        return "📶 Free WiFi is available throughout the station."
    else:
        return "🏢 Our station offers various amenities. Please specify what you're looking for: wheelchair access, washrooms, parking, water, elevators, ATM, or WiFi."

# --- Main Chatbot Loop ---
def run_chatbot():
    print("🤖 RoBERTa Metro Chatbot v2.0")
    print("=" * 40)
    print("Type 'exit' to quit")
    print("=" * 40)
    
    waiting_for_mode = False
    pending_source = None
    pending_destination = None
    
    while True:
        user_input = input("\n🧍 You: ").strip()
        
        if user_input.lower() == "exit":
            print("🤖 Bot: Thank you for using Metro Assistant. Have a great day! 👋")
            break
        
        if not user_input:
            print("🤖 Bot: Please say something!")
            continue
        
        # Handle mode selection
        if waiting_for_mode:
            mode = user_input.lower()
            if "metro" in mode and "bus" not in mode:
                print(f"🤖 Bot: 🚇 Take the metro from {pending_source} to {pending_destination}.")
                print("📍 Expected journey time: ~25 minutes")
                print("💰 Approximate fare: ₹30-60")
            elif "bus" in mode and "metro" not in mode:
                print(f"🤖 Bot: 🚌 Take the bus from {pending_source} to {pending_destination}.")
                print("📍 Expected journey time: ~45 minutes") 
                print("💰 Approximate fare: ₹15-25")
            elif "both" in mode or ("metro" in mode and "bus" in mode):
                print(f"🤖 Bot: 🚇🚌 Multi-modal route: Take metro from {pending_source}, then connect via bus to reach {pending_destination}.")
                print("📍 Expected journey time: ~35 minutes")
                print("💰 Total fare: ₹40-70")
            else:
                print("🤖 Bot: Please choose a valid option: Metro, Bus, or Both.")
                continue
            
            waiting_for_mode = False
            pending_source = None
            pending_destination = None
            continue
        
        # Classify intent
        intent, confidence = classify_intent(user_input)
        print(f"🔍 Intent: {intent} (Confidence: {confidence})")
        
        # Handle different intents
        if intent == "Chit Chat":
            response = respond_to_chitchat(user_input)
            print(f"🤖 Bot: {response}")
            
        elif intent == "Journey Planner":
            source, destination = extract_source_destination(user_input)
            if source and destination:
                print(f"🤖 Bot: 📍 Planning route from {source} to {destination}")
                print(f"🤖 Bot: {ask_mode_of_transport()}")
                waiting_for_mode = True
                pending_source = source
                pending_destination = destination
            else:
                print("🤖 Bot: 🗺️ I'd be happy to help plan your journey!")
                print("Please tell me your source and destination like:")
                print("• 'From Delhi to Mumbai'")
                print("• 'Go to Airport from CP'")
                print("• 'Travel from Home to Office'")
                
        elif intent == "Mode of Transport":
            print(f"🤖 Bot: {ask_mode_of_transport()}")
            print("💡 Tip: Metro is faster for long distances, Bus is economical for short trips!")
            
        elif intent == "Amenities":
            response = handle_amenities_query(user_input)
            print(f"🤖 Bot: {response}")
            
        else:
            print("🤖 Bot: 🤔 I didn't quite understand that. Can you please rephrase?")
            print("I can help you with:")
            print("• 🗺️ Journey planning")
            print("• 🚇 Transport modes")
            print("• 🏢 Station amenities")
            print("• 💬 General conversation")

if __name__ == "__main__":
    run_chatbot()