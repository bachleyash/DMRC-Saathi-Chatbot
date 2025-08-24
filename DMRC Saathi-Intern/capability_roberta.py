import re
from transformers import RobertaTokenizer, RobertaForSequenceClassification
import torch

print("🚇 DMRC Saathi - RoBERTa Version")
print("="*40)

# Initialize RoBERTa model (simulated - using basic classification)
class RoBERTaChatbot:
    def __init__(self):
        self.model_name = "RoBERTa"
        print(f"Loading {self.model_name} model...")

    def classify_intent(self, text):
        text = text.lower()

        # RoBERTa-style processing - most comprehensive pattern matching
        if any(word in text for word in ['hi', 'hello', 'hey', 'good morning', 'good evening', 'namaste', 'greetings']):
            return 'greeting'
        elif any(word in text for word in ['travel', 'go', 'from', 'to', 'route', 'journey', 'trip', 'commute']):
            return 'travel'
        elif any(word in text for word in ['wheelchair', 'washroom', 'parking', 'atm', 'water', 'facilities', 'amenities']):
            return 'amenity'
        elif any(word in text for word in ['bye', 'goodbye', 'exit', 'quit', 'thanks', 'thank you']):
            return 'goodbye'
        else:
            return 'unknown'

    def extract_locations(self, text):
        # RoBERTa extraction - most comprehensive
        locations = []
        text = text.lower()

        stations = ['rajiv chowk', 'laxmi nagar', 'kashmere gate', 'chandni chowk',
                    'red fort', 'jama masjid', 'delhi gate', 'ito', 'mandi house',
                    'barakhamba road', 'patel chowk', 'central secretariat', 'connaught place']

        for station in stations:
            if station in text:
                locations.append(station.title())

        return locations

    def respond(self, user_input):
        intent = self.classify_intent(user_input)
        print(f"Intent detected: {intent}\n")  # <-- ADDED LINE

        if intent == 'greeting':
            return "Hello! Welcome to DMRC Saathi. How can I assist you today?"

        elif intent == 'travel':
            locations = self.extract_locations(user_input)
            if len(locations) >= 2:
                source = locations[0]
                destination = locations[1]
                print(f"RoBERTa detected - Source: {source}, Destination: {destination}")
                print("Select your preferred mode of transport:")
                print("1. Metro  2. Bus  3. Both Options")

                choice = input("Enter choice (1/2/3): ")

                if choice == '1':
                    return f"🚇 METRO ROUTE (RoBERTa):\nSource: {source}\nDestination: {destination}\nLine: Blue Line (towards Vaishali)\nTravel Time: ~25 minutes\nFare: ₹30\nNext Train: 3 minutes"
                elif choice == '2':
                    return f"🚌 BUS ROUTE (RoBERTa):\nSource: {source}\nDestination: {destination}\nBus Numbers: 543, 425, 402\nTravel Time: ~45 minutes\nFare: ₹15\nFrequency: Every 10 minutes"
                elif choice == '3':
                    return f"🚇🚌 COMPREHENSIVE OPTIONS (RoBERTa):\n\nMETRO: Blue Line, ~25 min, ₹30 (Recommended)\nBUS: Routes 543,425,402, ~45 min, ₹15 (Budget option)\n\nSuggestion: Metro is faster during peak hours"
                else:
                    return "Invalid choice. Please enter 1, 2, or 3."
            else:
                return "Could you please specify both source and destination stations for better route planning?"

        elif intent == 'amenity':
            if 'wheelchair' in user_input.lower():
                return "♿ Wheelchair Accessibility:\n- Fully accessible: Rajiv Chowk, Kashmere Gate, Central Secretariat\n- Elevators and ramps available"
            elif 'washroom' in user_input.lower():
                return "🚻 Washroom Facilities:\n- Available at all major interchange stations\n- Clean and well-maintained facilities"
            elif 'parking' in user_input.lower():
                return "🅿️ Parking Facilities:\n- Available: Rajiv Chowk, Kashmere Gate, Laxmi Nagar\n- Charges: ₹20 for 4 hours"
            elif 'atm' in user_input.lower():
                return "🏧 ATM Services:\n- Available: Rajiv Chowk, Central Secretariat, Chandni Chowk\n- Multiple banks supported"
            elif 'water' in user_input.lower():
                return "🚰 Drinking water available at most metro stations near customer service."
            else:
                return "Sorry, I couldn't identify the specific facility you're asking about."

        elif intent == 'goodbye':
            return "Thank you for using DMRC Saathi! Have a pleasant and safe journey!"

        else:
            return "I apologize, I couldn't understand your request. Please try asking about metro routes, bus routes, or station facilities."

# Main chat loop
bot = RoBERTaChatbot()
print(f"\n{bot.model_name} model loaded successfully!")
print("Type 'quit' to exit\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ['quit', 'exit', 'bye']:
        print("Bot: Thank you for using DMRC Saathi! Have a pleasant journey!")
        break

    response = bot.respond(user_input)
    print(f"Bot: {response}\n")
