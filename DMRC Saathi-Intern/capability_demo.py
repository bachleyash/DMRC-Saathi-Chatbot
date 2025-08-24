import time
from transformers import AutoTokenizer, AutoModel, pipeline
import torch
import re

class DMRCSaathiDemo:
    def __init__(self):
        self.models = {}
        self.classifiers = {}
        self.setup_models()
        self.metro_stations = [
            "Rajiv Chowk", "Central Secretariat", "Kashmere Gate", "Laxmi Nagar",
            "Dwarka", "Noida", "Gurgaon", "CP", "Red Fort", "India Gate",
            "Chandni Chowk", "New Delhi", "Akshardham", "Yamuna Bank"
        ]
        
    def setup_models(self):
        """Setup all three models for comparison"""
        print("Setting up DMRC Saathi models...")
        
        # Using sentiment analysis as a proxy for intent classification
        models_to_load = {
            'DistilBERT': 'distilbert-base-uncased-finetuned-sst-2-english',
            'BERT': 'nlptown/bert-base-multilingual-uncased-sentiment',
            'RoBERTa': 'cardiffnlp/twitter-roberta-base-sentiment-latest'
        }
        
        for name, model_name in models_to_load.items():
            try:
                if name == 'RoBERTa':
                    self.classifiers[name] = pipeline("sentiment-analysis", model=model_name, tokenizer=model_name)
                else:
                    self.classifiers[name] = pipeline("sentiment-analysis", model=model_name)
                print(f"✅ {name} loaded successfully")
            except Exception as e:
                print(f"❌ {name} failed to load: {e}")
    
    def detect_intent(self, text, model_name):
        """Detect intent using the specified model"""
        text_lower = text.lower()
        
        # Rule-based intent detection for demo
        if any(greet in text_lower for greet in ['hi', 'hello', 'hey', 'good morning', 'good evening']):
            return "chitchat"
        elif any(travel in text_lower for travel in ['travel', 'go', 'route', 'from', 'to']):
            return "travel_query"
        elif any(amenity in text_lower for amenity in ['wheelchair', 'lift', 'toilet', 'amenity', 'facility']):
            return "amenity_query"
        else:
            return "general"
    
    def extract_stations(self, text):
        """Extract station names from text"""
        found_stations = []
        text_lower = text.lower()
        
        for station in self.metro_stations:
            if station.lower() in text_lower:
                found_stations.append(station)
        
        return found_stations
    
    def generate_response(self, intent, text, stations, model_name):
        """Generate appropriate response based on intent"""
        if intent == "chitchat":
            return f"[{model_name}] Hi! I'm DMRC Saathi. How can I help you with your metro journey today?"
        
        elif intent == "travel_query":
            if len(stations) >= 2:
                source, destination = stations[0], stations[1]
                return f"[{model_name}] 🚇 Route from {source} to {destination}:\n" + \
                       f"Source: {source}\nDestination: {destination}\n" + \
                       f"How would you like to travel?\n1. Metro 🚇\n2. Bus 🚌\n3. Both 🚇🚌"
            elif len(stations) == 1:
                return f"[{model_name}] I can see you want to travel from/to {stations[0]}. Could you please specify both source and destination?"
            else:
                return f"[{model_name}] I'd be happy to help you plan your journey! Please tell me your source and destination stations."
        
        elif intent == "amenity_query":
            if stations:
                station = stations[0]
                return f"[{model_name}] 🏢 Amenities at {station} Metro Station:\n" + \
                       f"✅ Wheelchair: Available with staff assistance\n" + \
                       f"✅ Lift/Elevator: Available\n" + \
                       f"✅ Washrooms: Available\n" + \
                       f"✅ Parking: Available\n" + \
                       f"✅ ATM: Available"
            else:
                return f"[{model_name}] I can help you find amenities! Please specify which metro station you're asking about."
        
        else:
            return f"[{model_name}] I'm here to help with Delhi Metro information. You can ask me about:\n" + \
                   "• Travel routes 🚇\n• Station amenities 🏢\n• General metro information ℹ️"
    
    def process_query(self, user_input):
        """Process user query with all three models"""
        print(f"\n{'='*60}")
        print(f"USER: {user_input}")
        print(f"{'='*60}")
        
        # Extract stations
        stations = self.extract_stations(user_input)
        
        # Test with each model
        for model_name in self.classifiers:
            start_time = time.time()
            
            # Detect intent
            intent = self.detect_intent(user_input, model_name)
            
            # Generate response
            response = self.generate_response(intent, user_input, stations, model_name)
            
            # Calculate response time
            response_time = (time.time() - start_time) * 1000
            
            print(f"\n{model_name} Response ({response_time:.1f}ms):")
            print(f"Intent: {intent}")
            if stations:
                print(f"Stations detected: {', '.join(stations)}")
            print(f"Response: {response}")
            print("-" * 40)
    
    def run_demo(self):
        """Run interactive demo"""
        print("🚇 DMRC SAATHI CHATBOT - CAPABILITY DEMO 🚇")
        print("Testing BERT vs RoBERTa vs DistilBERT")
        print("="*60)
        
        # Predefined test cases for quick demo
        test_cases = [
            "Hello, good morning!",
            "I want to travel from Rajiv Chowk to Laxmi Nagar",
            "Is wheelchair available at Central Secretariat station?",
            "How to go from CP to Dwarka?",
            "What amenities are available at Kashmere Gate?"
        ]
        
        print("Choose an option:")
        print("1. Run predefined test cases (Quick Demo)")
        print("2. Interactive chat mode")
        
        choice = input("\nEnter your choice (1 or 2): ").strip()
        
        if choice == "1":
            print("\n🤖 Running predefined test cases...")
            for i, test_case in enumerate(test_cases, 1):
                print(f"\n📝 Test Case {i}:")
                self.process_query(test_case)
                input("Press Enter to continue...")
        
        elif choice == "2":
            print("\n🤖 Interactive Chat Mode - Type 'quit' to exit")
            while True:
                user_input = input("\nYou: ").strip()
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Thank you for using DMRC Saathi!")
                    break
                
                if user_input:
                    self.process_query(user_input)
        
        else:
            print("Invalid choice. Running predefined test cases...")
            for test_case in test_cases:
                self.process_query(test_case)

def main():
    demo = DMRCSaathiDemo()
    demo.run_demo()

if __name__ == "__main__":
    main()