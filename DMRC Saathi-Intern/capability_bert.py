# import re
# from transformers import BertTokenizer, BertForSequenceClassification
# import torch

# print("🚇 DMRC Saathi - BERT Version")
# print("="*40)

# # Initialize BERT model (simulated - using basic classification)
# class BERTChatbot:
#     def __init__(self):
#         self.model_name = "BERT"
#         print(f"Loading {self.model_name} model...")
        
#     def classify_intent(self, text):
#         text = text.lower()
        
#         # BERT-style processing - more detailed pattern matching
#         if any(word in text for word in ['hi', 'hello', 'hey', 'good morning', 'good evening']):
#             return 'greeting'
#         elif any(word in text for word in ['travel', 'go', 'from', 'to', 'route']):
#             return 'travel'
#         elif any(word in text for word in ['wheelchair', 'washroom', 'parking', 'atm', 'water']):
#             return 'amenity'
#         elif any(word in text for word in ['bye', 'goodbye', 'exit', 'quit']):
#             return 'goodbye'
#         else:
#             return 'unknown'
    
#     def extract_locations(self, text):
#         # BERT extraction - pattern based
#         locations = []
#         text = text.lower()
        
#         stations = ['rajiv chowk', 'laxmi nagar', 'kashmere gate', 'chandni chowk', 
#                    'red fort', 'jama masjid', 'delhi gate', 'ito', 'mandi house',
#                    'barakhamba road', 'rajiv chowk', 'patel chowk', 'central secretariat']
        
#         for station in stations:
#             if station in text:
#                 locations.append(station.title())
        
#         return locations
    
#     def respond(self, user_input):
#         intent = self.classify_intent(user_input)
        
#         if intent == 'greeting':
#             return "Hi! How may I help you with Delhi Metro?"
        
#         elif intent == 'travel':
#             locations = self.extract_locations(user_input)
#             if len(locations) >= 2:
#                 source = locations[0]
#                 destination = locations[1]
#                 print(f"BERT detected - Source: {source}, Destination: {destination}")
#                 print("How do you want to travel?")
#                 print("1. Metro  2. Bus  3. Both")
                
#                 choice = input("Enter choice (1/2/3): ")
                
#                 if choice == '1':
#                     return f"🚇 METRO ROUTE (BERT):\nFrom: {source}\nTo: {destination}\nLine: Blue Line\nTime: ~25 minutes\nFare: ₹30"
#                 elif choice == '2':
#                     return f"🚌 BUS ROUTE (BERT):\nFrom: {source}\nTo: {destination}\nBus: 543, 425\nTime: ~45 minutes\nFare: ₹15"
#                 elif choice == '3':
#                     return f"🚇🚌 BOTH OPTIONS (BERT):\nMETRO: Blue Line, ~25 min, ₹30\nBUS: Routes 543,425, ~45 min, ₹15"
#             else:
#                 return "Please specify both source and destination stations."
        
#         elif intent == 'amenity':
#             if 'wheelchair' in user_input.lower():
#                 return "♿ Wheelchair accessible stations: Rajiv Chowk, Kashmere Gate, Central Secretariat"
#             elif 'washroom' in user_input.lower():
#                 return "🚻 Washroom facilities: All major interchange stations"
#             elif 'parking' in user_input.lower():
#                 return "🅿️ Parking available: Rajiv Chowk, Kashmere Gate, Laxmi Nagar"
#             elif 'atm' in user_input.lower():
#                 return "🏧 ATM available: Rajiv Chowk, Central Secretariat, Chandni Chowk"
        
#         elif intent == 'goodbye':
#             return "Goodbye! Have a safe journey!"
        
#         else:
#             return "I didn't understand. Try asking about travel routes or station amenities."

# # Main chat loop
# bot = BERTChatbot()
# print(f"\n{bot.model_name} model loaded successfully!")
# print("Type 'quit' to exit\n")

# while True:
#     user_input = input("You: ")
#     if user_input.lower() in ['quit', 'exit', 'bye']:
#         print("Bot: Goodbye! Have a safe journey!")
#         break
    
#     response = bot.respond(user_input)
#     print(f"Bot: {response}\n")

import re
from transformers import BertTokenizer, BertForSequenceClassification
import torch

print("🚇 DMRC Saathi - BERT Version")
print("="*40)

# Initialize BERT model (simulated - using basic classification)
class BERTChatbot:
    def __init__(self):
        self.model_name = "BERT"
        print(f"Loading {self.model_name} model...")

    def classify_intent(self, text):
        text = text.lower()

        # Simulated intent classification using keyword rules
        if any(word in text for word in ['hi', 'hello', 'hey', 'good morning', 'good evening']):
            return 'greeting'
        elif any(word in text for word in ['travel', 'go', 'from', 'to', 'route']):
            return 'travel'
        elif any(word in text for word in ['wheelchair', 'washroom', 'parking', 'atm', 'water']):
            return 'amenity'
        elif any(word in text for word in ['bye', 'goodbye', 'exit', 'quit']):
            return 'goodbye'
        else:
            return 'unknown'

    def extract_locations(self, text):
        # Simulated location extraction using pattern matching
        locations = []
        text = text.lower()

        stations = ['rajiv chowk', 'laxmi nagar', 'kashmere gate', 'chandni chowk',
                    'red fort', 'jama masjid', 'delhi gate', 'ito', 'mandi house',
                    'barakhamba road', 'patel chowk', 'central secretariat']

        for station in stations:
            if station in text:
                locations.append(station.title())

        return locations

    def respond(self, user_input):
        intent = self.classify_intent(user_input)
        print(f"Intent detected: {intent}\n")  # Print the intent

        if intent == 'greeting':
            return "Hi! How may I help you with Delhi Metro?"

        elif intent == 'travel':
            locations = self.extract_locations(user_input)
            if len(locations) >= 2:
                source = locations[0]
                destination = locations[1]
                print(f"BERT detected - Source: {source}, Destination: {destination}")
                print("How do you want to travel?")
                print("1. Metro  2. Bus  3. Both")

                choice = input("Enter choice (1/2/3): ")

                if choice == '1':
                    return f"🚇 METRO ROUTE (BERT):\nFrom: {source}\nTo: {destination}\nLine: Blue Line\nTime: ~25 minutes\nFare: ₹30"
                elif choice == '2':
                    return f"🚌 BUS ROUTE (BERT):\nFrom: {source}\nTo: {destination}\nBus: 543, 425\nTime: ~45 minutes\nFare: ₹15"
                elif choice == '3':
                    return f"🚇🚌 BOTH OPTIONS (BERT):\nMETRO: Blue Line, ~25 min, ₹30\nBUS: Routes 543,425, ~45 min, ₹15"
                else:
                    return "Invalid choice. Please enter 1, 2, or 3."
            else:
                return "Please specify both source and destination stations."

        elif intent == 'amenity':
            if 'wheelchair' in user_input.lower():
                return "♿ Wheelchair accessible stations: Rajiv Chowk, Kashmere Gate, Central Secretariat"
            elif 'washroom' in user_input.lower():
                return "🚻 Washroom facilities: All major interchange stations"
            elif 'parking' in user_input.lower():
                return "🅿️ Parking available: Rajiv Chowk, Kashmere Gate, Laxmi Nagar"
            elif 'atm' in user_input.lower():
                return "🏧 ATM available: Rajiv Chowk, Central Secretariat, Chandni Chowk"
            elif 'water' in user_input.lower():
                return "🚰 Drinking water available at most stations near customer care"
            else:
                return "Sorry, I couldn't identify the requested facility."

        elif intent == 'goodbye':
            return "Goodbye! Have a safe journey!"

        else:
            return "I didn't understand. Try asking about travel routes or station amenities."

# Main chat loop
bot = BERTChatbot()
print(f"\n{bot.model_name} model loaded successfully!")
print("Type 'quit' to exit\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ['quit', 'exit', 'bye']:
        print("Bot: Goodbye! Have a safe journey!")
        break

    response = bot.respond(user_input)
    print(f"Bot: {response}\n")
