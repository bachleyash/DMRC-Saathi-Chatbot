import re
from transformers import DistilBertTokenizer, DistilBertForSequenceClassification
import torch

print("🚇 DMRC Saathi - DistilBERT Version")
print("="*40)

# Initialize DistilBERT model (simulated - using basic classification)
class DistilBERTChatbot:
    def __init__(self):
        self.model_name = "DistilBERT"
        print(f"Loading {self.model_name} model...")

    def classify_intent(self, text):
        text = text.lower()

        # Simple intent classification
        if any(greet in text for greet in ['hi', 'hello', 'hey', 'good morning', 'good evening']):
            return 'chitchat'
        elif any(word in text for word in ['travel', 'from', 'to', 'go']):
            return 'journey_planner'
        elif any(word in text for word in ['wheelchair', 'washroom', 'parking', 'atm', 'water']):
            return 'amenity'
        elif any(word in text for word in ['bye', 'exit', 'thank you']):
            return 'goodbye'
        else:
            return 'unknown'

    def extract_locations(self, text):
        # Simple location extraction
        text = text.lower()
        stations = ['rajiv chowk', 'laxmi nagar', 'kashmere gate', 'chandni chowk']
        locations = [station.title() for station in stations if station in text]
        return locations

    def respond(self, user_input):
        intent = self.classify_intent(user_input)
        print(f"🔍 Intent Detected: {intent.capitalize()}")

        if intent == 'chitchat':
            return "Hi there! How can I assist you with your metro journey?"

        elif intent == 'journey_planner':
            locations = self.extract_locations(user_input)
            if len(locations) >= 2:
                source, destination = locations[0], locations[1]
                print(f"🗺️ Source: {source} → Destination: {destination}")
                print("Select your mode of transport:")
                print("1. Metro  2. Bus  3. Both")

                choice = input("Enter choice (1/2/3): ")

                if choice == '1':
                    return f"🚇 Metro Route:\nFrom {source} to {destination}\nBlue Line • ~25 mins • ₹30"
                elif choice == '2':
                    return f"🚌 Bus Route:\nFrom {source} to {destination}\nBus No: 543\n~45 mins • ₹15"
                elif choice == '3':
                    return (f"🚇🚌 Combined Options:\n"
                            f"Metro: ~25 mins, ₹30\n"
                            f"Bus: ~45 mins, ₹15")
            else:
                return "Please mention both source and destination stations."

        elif intent == 'amenity':
            if 'wheelchair' in user_input:
                return "♿ Wheelchair accessible stations: Rajiv Chowk, Kashmere Gate"
            elif 'washroom' in user_input:
                return "🚻 Washrooms available at major interchange stations"
            elif 'parking' in user_input:
                return "🅿️ Parking is available at Rajiv Chowk and Kashmere Gate"
            elif 'atm' in user_input:
                return "🏧 ATMs are available at major stations like Chandni Chowk"
            else:
                return "Please specify the facility you're looking for."

        elif intent == 'goodbye':
            return "Thank you! Have a safe and pleasant journey. 😊"

        else:
            return "Sorry, I didn't understand that. Please try asking about routes or amenities."

# Main chat loop
bot = DistilBERTChatbot()
print(f"\n{bot.model_name} model loaded and ready!")
print("Type 'quit' to exit\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ['quit', 'exit', 'bye']:
        print("Bot: Goodbye! Take care. 👋")
        break

    response = bot.respond(user_input)
    print(f"Bot: {response}\n")
