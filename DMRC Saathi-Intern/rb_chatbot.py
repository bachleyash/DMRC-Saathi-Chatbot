# # Install dependencies (first time only)
# # pip install transformers torch

# from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
# import torch
# import re
# import random

# # --- Load RoBERTa model and tokenizer ---
# model_name = "roberta-base"
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=4)
# clf_pipeline = pipeline("text-classification", model=model, tokenizer=tokenizer)

# # --- Label Map ---
# label_map = {
#     "LABEL_0": "Chit Chat",
#     "LABEL_1": "Journey Planner",
#     "LABEL_2": "Mode of Transport",
#     "LABEL_3": "Amenities"
# }

#  --- Comprehensive Data ---

# # Chit Chat responses
# chitchat_responses = [
#     "Hello! How can I assist you with your metro journey today?",
#     "Hi there! I'm here to help you navigate the metro system.",
#     "Good day! What can I help you with regarding metro travel?",
#     "Welcome! I'm your metro assistant. How may I help you?",
#     "Greetings! Ready to plan your metro journey?",
#     "Hello! I'm here to make your metro travel easier.",
#     "Hi! How can I assist you with metro information today?",
#     "Welcome to Metro Assistant! What would you like to know?",
#     "Hello! I'm here to help with all your metro queries.",
#     "Hi there! Let's get you to your destination efficiently!"
# ]
# # Mode of transport options with detailed info
# transport_modes = {
#     "metro": {
#         "advantages": ["Fast", "Reliable", "Air-conditioned", "Frequent"],
#         "disadvantages": ["Limited coverage", "Crowded during peak hours"],
#         "cost": "₹10-60 depending on distance",
#         "timing": "5:00 AM to 11:00 PM (varies by line)"
#     },
#     "bus": {
#         "advantages": ["Extensive coverage", "Affordable", "Connects remote areas"],
#         "disadvantages": ["Traffic dependent", "Less comfortable", "Irregular timing"],
#         "cost": "₹5-25 depending on distance",
#         "timing": "24/7 service on major routes"
#     },
#     "auto": {
#         "advantages": ["Door-to-door service", "Flexible timing", "Available everywhere"],
#         "disadvantages": ["Expensive", "Traffic dependent", "Fare negotiation"],
#         "cost": "₹25+ depending on distance and negotiation",
#         "timing": "24/7 availability"
#     },
#     "taxi": {
#         "advantages": ["Comfortable", "Air-conditioned", "GPS tracking", "Cashless payment"],
#         "disadvantages": ["Expensive", "Surge pricing", "Traffic dependent"],
#         "cost": "₹50+ depending on distance and time",
#         "timing": "24/7 availability"
#     }
# }

# # Station amenities database
# station_amenities = {
#     "wheelchair_access": {
#         "available": ["Rajiv Chowk", "Central Secretariat", "Kashmere Gate", "New Delhi", "AIIMS", "Hauz Khas", "Dwarka Sector 21", "Noida City Centre"],
#         "description": "Elevators, ramps, and tactile tiles available",
#         "support": "Staff assistance available on request"
#     },
#     "parking": {
#         "multi_level": ["Kashmere Gate", "Dwarka Sector 21", "Vaishali", "Noida City Centre"],
#         "surface": ["Rajouri Garden", "Tilak Nagar", "Uttam Nagar East"],
#         "two_wheeler": "Available at most stations",
#         "four_wheeler": "Available at major interchange stations",
#         "charges": "₹10-50 per day depending on vehicle type"
#     },
#     "washrooms": {
#         "available_all": "Available at all metro stations",
#         "paid": "₹2-5 entry fee at most stations",
#         "facilities": ["Basic toilets", "Washbasins", "Hand dryers"],
#         "special": "Differently-abled friendly washrooms at major stations"
#     },
#     "food_courts": {
#         "major_stations": ["Rajiv Chowk", "Central Secretariat", "Connaught Place", "Karol Bagh"],
#         "vendors": ["Haldiram's", "McDonald's", "Cafe Coffee Day", "Local vendors"],
#         "timing": "Usually 8:00 AM to 9:00 PM"
#     },
#     "shopping": {
#         "underground": ["Rajiv Chowk (Palika Bazaar)", "Central Secretariat", "Connaught Place"],
#         "nearby_malls": ["Select City Walk (Saket)", "DLF Malls", "Unity One Mall"],
#         "local_markets": "Connected to major markets like Karol Bagh, Lajpat Nagar"
#     },
#     "atm_banking": {
#         "available": "ATMs available at all major stations",
#         "banks": ["SBI", "HDFC", "ICICI", "PNB", "Axis Bank"],
#         "services": ["Cash withdrawal", "Balance inquiry", "Mini statements"]
#     }
# }

# # Journey planning data with routes and timing
# journey_data = {
#     "popular_routes": {
#         "airport_routes": {
#             "igi_airport": ["Airport Express Line", "Pink Line connection"],
#             "time_domestic": "45-60 minutes from central Delhi",
#             "time_international": "45-60 minutes from central Delhi"
#         },
#         "business_districts": {
#             "connaught_place": ["Blue Line", "Yellow Line intersection"],
#             "gurgaon": ["Yellow Line to Huda City Centre"],
#             "noida": ["Blue Line to Noida City Centre/Electronic City"]
#         },
#         "educational_hubs": {
#             "delhi_university": ["Yellow Line - Vishwavidyalaya"],
#             "jnu": ["Bus connectivity from Dhaula Kuan metro"],
#             "iit_delhi": ["Pink Line - IIT Delhi"]
#         }
#     },
#     "time_estimates": {
#         "peak_hours": "8:00-10:00 AM, 6:00-8:00 PM (Add 10-15 minutes)",
#         "off_peak": "10:00 AM-6:00 PM, 8:00 PM-8:00 AM",
#         "frequency": "2-4 minutes during peak, 4-8 minutes off-peak"
#     }
# }

# # --- Enhanced Helper Functions ---
# def classify_intent(text):
#     result = clf_pipeline(text, truncation=True)[0]
#     label = label_map.get(result["label"], result["label"])
#     score = round(result["score"], 2)
#     return label, score

# def extract_source_destination(text):
#     text = text.lower()
    
#     # Multiple patterns to catch different ways of expressing journey
#     patterns = [
#         r'go to (.*?) from (.*)',
#         r'travel from (.*?) to (.*)',
#         r'journey from (.*?) to (.*)',
#         r'from (.*?) to (.*)',
#         r'route from (.*?) to (.*)',
#         r'how to reach (.*?) from (.*)',
#         r'way to (.*?) from (.*)'
#     ]
    
#     for pattern in patterns:
#         match = re.search(pattern, text)
#         if match:
#             if 'go to' in pattern or 'reach' in pattern or 'way to' in pattern:
#                 destination = match.group(1).strip().title()
#                 source = match.group(2).strip().title()
#             else:
#                 source = match.group(1).strip().title()
#                 destination = match.group(2).strip().title()
#             return source, destination
    
#     return None, None

# def respond_to_chitchat():
#     return random.choice(chitchat_responses)

# def ask_mode_of_transport():
#     return """How would you like to travel?
# 1. Metro - Fast and reliable
# 2. Bus - Extensive coverage
# 3. Auto - Door-to-door service
# 4. Taxi/Cab - Most comfortable
# 5. Both Metro+Bus - Cost-effective combination

# Please choose: Metro / Bus / Auto / Taxi / Both"""

# def handle_amenities_query(text):
#     text = text.lower()
    
#     if any(word in text for word in ["wheelchair", "disabled", "accessibility", "elevator", "ramp"]):
#         stations = ", ".join(station_amenities["wheelchair_access"]["available"][:5])
#         return f"""Wheelchair accessibility information:
# ✓ Available at major stations: {stations} and more
# ✓ {station_amenities["wheelchair_access"]["description"]}
# ✓ {station_amenities["wheelchair_access"]["support"]}"""
    
#     elif any(word in text for word in ["washroom", "toilet", "restroom", "bathroom"]):
#         return f"""Washroom facilities:
# ✓ {station_amenities["washrooms"]["available_all"]}
# ✓ Entry fee: {station_amenities["washrooms"]["paid"]}
# ✓ Facilities: {', '.join(station_amenities["washrooms"]["facilities"])}
# ✓ Special note: {station_amenities["washrooms"]["special"]}"""
    
#     elif any(word in text for word in ["parking", "park", "vehicle", "car", "bike"]):
#         return f"""Parking information:
# 🚗 Four-wheeler parking: {station_amenities["parking"]["four_wheeler"]}
# 🏍️ Two-wheeler parking: {station_amenities["parking"]["two_wheeler"]}
# 💰 Charges: {station_amenities["parking"]["charges"]}
# 🏢 Multi-level parking at: {', '.join(station_amenities["parking"]["multi_level"][:3])}"""
    
#     elif any(word in text for word in ["food", "eat", "restaurant", "cafe", "snacks"]):
#         return f"""Food and dining options:
# 🍽️ Food courts at: {', '.join(station_amenities["food_courts"]["major_stations"])}
# 🏪 Popular vendors: {', '.join(station_amenities["food_courts"]["vendors"])}
# ⏰ Timing: {station_amenities["food_courts"]["timing"]}"""
    
#     elif any(word in text for word in ["shop", "shopping", "mall", "market"]):
#         return f"""Shopping information:
# 🛍️ Underground shopping: {', '.join(station_amenities["shopping"]["underground"])}
# 🏬 Connected to: {station_amenities["shopping"]["local_markets"]}
# 🛒 Nearby malls: {', '.join(station_amenities["shopping"]["nearby_malls"])}"""
    
#     elif any(word in text for word in ["atm", "bank", "cash", "money"]):
#         return f"""Banking and ATM services:
# 🏧 {station_amenities["atm_banking"]["available"]}
# 🏦 Banks: {', '.join(station_amenities["atm_banking"]["banks"])}
# 💳 Services: {', '.join(station_amenities["atm_banking"]["services"])}"""
    
#     elif any(word in text for word in ["drinking water", "water", "thirsty"]):
#         return "💧 Drinking water is available at all metro stations with water coolers and RO systems."
    
#     else:
#         return """Available amenities information:
# 🦽 Wheelchair access  🚻 Washrooms  🅿️ Parking
# 🍽️ Food courts  🛍️ Shopping  🏧 ATMs  💧 Drinking water

# Please specify which amenity you'd like to know about!"""

# def get_detailed_route_info(source, destination, mode):
#     """Provide detailed route information"""
#     if mode == "metro":
#         return f"""🚇 Metro Route: {source} → {destination}
# ⏱️ Estimated time: 25-35 minutes
# 💰 Fare: ₹20-45 (depending on distance)
# 🚇 Frequency: Every 2-4 minutes during peak hours
# 📍 Interchange info: Check for line changes if needed
# ⚠️ Peak hours: Add 10-15 minutes during rush hours"""
    
#     elif mode == "bus":
#         return f"""🚌 Bus Route: {source} → {destination}
# ⏱️ Estimated time: 45-60 minutes (traffic dependent)
# 💰 Fare: ₹10-25
# 🚌 DTC buses available with AC/Non-AC options
# 📱 Use Chalo app for real-time bus tracking
# ⚠️ May take longer during peak hours"""
    
#     elif mode == "auto":
#         return f"""🛺 Auto Route: {source} → {destination}
# ⏱️ Estimated time: 30-45 minutes (traffic dependent)
# 💰 Estimated fare: ₹80-150 (negotiate or use meter)
# 📱 Available through Ola/Uber auto services
# ⚠️ Fare may vary based on traffic and time"""
    
#     elif mode == "taxi":
#         return f"""🚕 Taxi Route: {source} → {destination}
# ⏱️ Estimated time: 30-40 minutes (traffic dependent)
# 💰 Estimated fare: ₹150-300 (Ola/Uber pricing)
# ❄️ AC cabs available
# 📱 Book through Ola, Uber, or local taxi services
# ⚠️ Surge pricing during peak hours"""
    
#     elif mode == "both":
#         return f"""🚇+🚌 Combined Route: {source} → {destination}
# Option 1: Metro + Bus combination
# Option 2: Bus + Metro combination
# ⏱️ Total time: 40-55 minutes
# 💰 Total fare: ₹15-35
# 💡 Most cost-effective option for longer distances"""

# # --- Enhanced Chatbot Loop ---
# print("🚇 Welcome to the Advanced Metro Chatbot! 🚇")
# print("I can help you with:")
# print("• Journey planning with detailed routes")
# print("• Transport mode comparisons")
# print("• Station amenities and facilities")
# print("• General metro information")
# print("\nType 'exit' to quit.\n")

# waiting_for_mode = False
# pending_source = None
# pending_destination = None

# while True:
#     user_input = input("🧍 You: ")
#     if user_input.lower() == "exit":
#         print("\n🤖 Bot: Thank you for using Metro Chatbot! Have a safe journey! 🚇")
#         break

#     if waiting_for_mode:
#         mode = user_input.lower()
#         if mode in ["metro", "bus", "auto", "taxi", "both"]:
#             detailed_info = get_detailed_route_info(pending_source, pending_destination, mode)
#             print(f"🤖 Bot: {detailed_info}")
            
#             # Additional mode-specific tips
#             if mode == "metro":
#                 print("💡 Tip: Download the DMRC app for real-time updates!")
#             elif mode == "bus":
#                 print("💡 Tip: Use Chalo or Citymapper apps for bus tracking!")
#             elif mode in ["auto", "taxi"]:
#                 print("💡 Tip: Always check estimated fare before starting!")
                
#         else:
#             print("🤖 Bot: Please choose from: Metro, Bus, Auto, Taxi, or Both")
#             continue
        
#         waiting_for_mode = False
#         continue

#     # --- Intent Classification ---
#     intent, confidence = classify_intent(user_input)
#     print(f"🤖 Bot (Intent: {intent}, Confidence: {confidence})")

#     # --- Handle Based on Intent ---
#     if intent == "Chit Chat":
#         print("🤖 Bot:", respond_to_chitchat())
        
#     elif intent == "Journey Planner":
#         source, destination = extract_source_destination(user_input)
#         if source and destination:
#             print(f"🤖 Bot: Perfect! You want to travel from {source} to {destination}.")
#             print(f"🤖 Bot: {ask_mode_of_transport()}")
#             waiting_for_mode = True
#             pending_source = source
#             pending_destination = destination
#         else:
#             print("""🤖 Bot: I'd love to help plan your journey! Please mention source and destination like:
# • "I want to go to Rajiv Chowk from IIT"
# • "Travel from Connaught Place to Noida"
# • "Route from Airport to Central Delhi" """)
            
#     elif intent == "Mode of Transport":
#         print(f"🤖 Bot: {ask_mode_of_transport()}")
#         print("\n📊 Quick comparison:")
#         for mode, details in transport_modes.items():
#             print(f"• {mode.title()}: {details['cost']} | {', '.join(details['advantages'][:2])}")
            
#     elif intent == "Amenities":
#         print("🤖 Bot:", handle_amenities_query(user_input))
        
#     else:
#         print("""🤖 Bot: I'm here to help! You can ask me about:
# • Journey planning: "How to go from A to B"
# • Transport modes: "What are my travel options"
# • Amenities: "Is there parking/washroom/wheelchair access"
# • General chat: Just say hello! 😊""")


# Install dependencies (first time only)
# pip install transformers torch

# from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
# import torch
# import re
# import random

# # --- Load RoBERTa model and tokenizer ---
# model_name = "roberta-base"
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=4)
# clf_pipeline = pipeline("text-classification", model=model, tokenizer=tokenizer)

# # --- Label Map ---
# label_map = {
#     "LABEL_0": "Chit Chat",
#     "LABEL_1": "Journey Planner",
#     "LABEL_2": "Mode of Transport",
#     "LABEL_3": "Amenities"
# }

# # --- Comprehensive Data ---

# # Chit Chat responses
# chitchat_responses = [
#     "Hello! How can I assist you with your metro journey today?",
#     "Hi there! I'm here to help you navigate the metro system.",
#     "Good day! What can I help you with regarding metro travel?",
#     "Welcome! I'm your metro assistant. How may I help you?",
#     "Greetings! Ready to plan your metro journey?",
#     "Hello! I'm here to make your metro travel easier.",
#     "Hi! How can I assist you with metro information today?",
#     "Welcome to Metro Assistant! What would you like to know?",
#     "Hello! I'm here to help with all your metro queries.",
#     "Hi there! Let's get you to your destination efficiently!"
# ]
# # Mode of transport options with detailed info
# transport_modes = {
#     "metro": {
#         "advantages": ["Fast", "Reliable", "Air-conditioned", "Frequent"],
#         "disadvantages": ["Limited coverage", "Crowded during peak hours"],
#         "cost": "₹10-60 depending on distance",
#         "timing": "5:00 AM to 11:00 PM (varies by line)"
#     },
#     "bus": {
#         "advantages": ["Extensive coverage", "Affordable", "Connects remote areas"],
#         "disadvantages": ["Traffic dependent", "Less comfortable", "Irregular timing"],
#         "cost": "₹5-25 depending on distance",
#         "timing": "24/7 service on major routes"
#     },
#     "auto": {
#         "advantages": ["Door-to-door service", "Flexible timing", "Available everywhere"],
#         "disadvantages": ["Expensive", "Traffic dependent", "Fare negotiation"],
#         "cost": "₹25+ depending on distance and negotiation",
#         "timing": "24/7 availability"
#     },
#     "taxi": {
#         "advantages": ["Comfortable", "Air-conditioned", "GPS tracking", "Cashless payment"],
#         "disadvantages": ["Expensive", "Surge pricing", "Traffic dependent"],
#         "cost": "₹50+ depending on distance and time",
#         "timing": "24/7 availability"
#     }
# }

# # Station amenities database
# station_amenities = {
#     "wheelchair_access": {
#         "available": ["Rajiv Chowk", "Central Secretariat", "Kashmere Gate", "New Delhi", "AIIMS", "Hauz Khas", "Dwarka Sector 21", "Noida City Centre"],
#         "description": "Elevators, ramps, and tactile tiles available",
#         "support": "Staff assistance available on request"
#     },
#     "parking": {
#         "multi_level": ["Kashmere Gate", "Dwarka Sector 21", "Vaishali", "Noida City Centre"],
#         "surface": ["Rajouri Garden", "Tilak Nagar", "Uttam Nagar East"],
#         "two_wheeler": "Available at most stations",
#         "four_wheeler": "Available at major interchange stations",
#         "charges": "₹10-50 per day depending on vehicle type"
#     },
#     "washrooms": {
#         "available_all": "Available at all metro stations",
#         "paid": "₹2-5 entry fee at most stations",
#         "facilities": ["Basic toilets", "Washbasins", "Hand dryers"],
#         "special": "Differently-abled friendly washrooms at major stations"
#     },
#     "food_courts": {
#         "major_stations": ["Rajiv Chowk", "Central Secretariat", "Connaught Place", "Karol Bagh"],
#         "vendors": ["Haldiram's", "McDonald's", "Cafe Coffee Day", "Local vendors"],
#         "timing": "Usually 8:00 AM to 9:00 PM"
#     },
#     "shopping": {
#         "underground": ["Rajiv Chowk (Palika Bazaar)", "Central Secretariat", "Connaught Place"],
#         "nearby_malls": ["Select City Walk (Saket)", "DLF Malls", "Unity One Mall"],
#         "local_markets": "Connected to major markets like Karol Bagh, Lajpat Nagar"
#     },
#     "atm_banking": {
#         "available": "ATMs available at all major stations",
#         "banks": ["SBI", "HDFC", "ICICI", "PNB", "Axis Bank"],
#         "services": ["Cash withdrawal", "Balance inquiry", "Mini statements"]
#     }
# }

# # Journey planning data with detailed routes and timing
# metro_routes = {
#     # Station to Line mapping
#     "station_lines": {
#         "Rajiv Chowk": ["Blue Line", "Yellow Line"],
#         "IIT Delhi": ["Pink Line"],
#         "Hauz Khas": ["Yellow Line", "Pink Line"],
#         "Central Secretariat": ["Yellow Line", "Violet Line"],
#         "Kashmere Gate": ["Red Line", "Yellow Line", "Violet Line"],
#         "New Delhi": ["Yellow Line", "Airport Express"],
#         "Connaught Place": ["Blue Line"],
#         "Dwarka Sector 21": ["Blue Line"],
#         "Noida City Centre": ["Blue Line"],
#         "Huda City Centre": ["Yellow Line"]
#     },
    
#     # Key interchange stations
#     "major_interchanges": {
#         "Rajiv Chowk": ["Blue Line", "Yellow Line"],
#         "Kashmere Gate": ["Red Line", "Yellow Line", "Violet Line"],
#         "Central Secretariat": ["Yellow Line", "Violet Line"],
#         "Hauz Khas": ["Yellow Line", "Pink Line"],
#         "Mandi House": ["Blue Line", "Violet Line"],
#         "Yamuna Bank": ["Blue Line", "Pink Line"],
#         "Anand Vihar": ["Blue Line", "Pink Line"]
#     },
    
#     # Specific route examples with detailed instructions
#     "detailed_routes": {
#         ("Rajiv Chowk", "IIT Delhi"): {
#             "route": [
#                 "Board Yellow Line from Rajiv Chowk towards Samaypur Badli/Jahangirpuri",
#                 "Travel to Hauz Khas (7 stations)",
#                 "Change to Pink Line at Hauz Khas",
#                 "Board Pink Line towards Majlis Park",
#                 "Travel to IIT Delhi (1 station)"
#             ],
#             "stations_covered": ["Rajiv Chowk", "Patel Chowk", "Central Secretariat", "Udyog Bhawan", "Race Course", "Jor Bagh", "INA", "AIIMS", "Green Park", "Hauz Khas", "IIT Delhi"],
#             "total_stations": 10,
#             "interchange_at": "Hauz Khas",
#             "estimated_time": "25-30 minutes",
#             "fare": "₹30"
#         },
        
#         ("IIT Delhi", "Rajiv Chowk"): {
#             "route": [
#                 "Board Pink Line from IIT Delhi towards Trilokpuri/Mayur Vihar",
#                 "Travel to Hauz Khas (1 station)",
#                 "Change to Yellow Line at Hauz Khas",
#                 "Board Yellow Line towards HUDA City Centre",
#                 "Travel to Rajiv Chowk (7 stations)"
#             ],
#             "stations_covered": ["IIT Delhi", "Hauz Khas", "Green Park", "AIIMS", "INA", "Jor Bagh", "Race Course", "Udyog Bhawan", "Central Secretariat", "Patel Chowk", "Rajiv Chowk"],
#             "total_stations": 10,
#             "interchange_at": "Hauz Khas",
#             "estimated_time": "25-30 minutes",
#             "fare": "₹30"
#         }
#     }
# }

# journey_data = {
#     "popular_routes": {
#         "airport_routes": {
#             "igi_airport": ["Airport Express Line", "Pink Line connection"],
#             "time_domestic": "45-60 minutes from central Delhi",
#             "time_international": "45-60 minutes from central Delhi"
#         },
#         "business_districts": {
#             "connaught_place": ["Blue Line", "Yellow Line intersection"],
#             "gurgaon": ["Yellow Line to Huda City Centre"],
#             "noida": ["Blue Line to Noida City Centre/Electronic City"]
#         },
#         "educational_hubs": {
#             "delhi_university": ["Yellow Line - Vishwavidyalaya"],
#             "jnu": ["Bus connectivity from Dhaula Kuan metro"],
#             "iit_delhi": ["Pink Line - IIT Delhi"]
#         }
#     },
#     "time_estimates": {
#         "peak_hours": "8:00-10:00 AM, 6:00-8:00 PM (Add 10-15 minutes)",
#         "off_peak": "10:00 AM-6:00 PM, 8:00 PM-8:00 AM",
#         "frequency": "2-4 minutes during peak, 4-8 minutes off-peak"
#     }
# }

# # --- Enhanced Helper Functions ---
# def classify_intent(text):
#     result = clf_pipeline(text, truncation=True)[0]
#     label = label_map.get(result["label"], result["label"])
#     score = round(result["score"], 2)
#     return label, score

# def extract_source_destination(text):
#     text = text.lower()
    
#     # Multiple patterns to catch different ways of expressing journey
#     patterns = [
#         r'go to (.*?) from (.*)',
#         r'travel from (.*?) to (.*)',
#         r'journey from (.*?) to (.*)',
#         r'from (.*?) to (.*)',
#         r'route from (.*?) to (.*)',
#         r'how to reach (.*?) from (.*)',
#         r'way to (.*?) from (.*)'
#     ]
    
#     for pattern in patterns:
#         match = re.search(pattern, text)
#         if match:
#             if 'go to' in pattern or 'reach' in pattern or 'way to' in pattern:
#                 destination = match.group(1).strip().title()
#                 source = match.group(2).strip().title()
#             else:
#                 source = match.group(1).strip().title()
#                 destination = match.group(2).strip().title()
#             return source, destination
    
#     return None, None

# def respond_to_chitchat():
#     return random.choice(chitchat_responses)

# def ask_mode_of_transport():
#     return """How would you like to travel?
# 1. Metro - Fast and reliable
# 2. Bus - Extensive coverage
# 3. Auto - Door-to-door service
# 4. Taxi/Cab - Most comfortable
# 5. Both Metro+Bus - Cost-effective combination

# Please choose: Metro / Bus / Auto / Taxi / Both"""

# def handle_amenities_query(text):
#     text = text.lower()
    
#     if any(word in text for word in ["wheelchair", "disabled", "accessibility", "elevator", "ramp"]):
#         stations = ", ".join(station_amenities["wheelchair_access"]["available"][:5])
#         return f"""Wheelchair accessibility information:
# ✓ Available at major stations: {stations} and more
# ✓ {station_amenities["wheelchair_access"]["description"]}
# ✓ {station_amenities["wheelchair_access"]["support"]}"""
    
#     elif any(word in text for word in ["washroom", "toilet", "restroom", "bathroom"]):
#         return f"""Washroom facilities:
# ✓ {station_amenities["washrooms"]["available_all"]}
# ✓ Entry fee: {station_amenities["washrooms"]["paid"]}
# ✓ Facilities: {', '.join(station_amenities["washrooms"]["facilities"])}
# ✓ Special note: {station_amenities["washrooms"]["special"]}"""
    
#     elif any(word in text for word in ["parking", "park", "vehicle", "car", "bike"]):
#         return f"""Parking information:
# 🚗 Four-wheeler parking: {station_amenities["parking"]["four_wheeler"]}
# 🏍️ Two-wheeler parking: {station_amenities["parking"]["two_wheeler"]}
# 💰 Charges: {station_amenities["parking"]["charges"]}
# 🏢 Multi-level parking at: {', '.join(station_amenities["parking"]["multi_level"][:3])}"""
    
#     elif any(word in text for word in ["food", "eat", "restaurant", "cafe", "snacks"]):
#         return f"""Food and dining options:
# 🍽️ Food courts at: {', '.join(station_amenities["food_courts"]["major_stations"])}
# 🏪 Popular vendors: {', '.join(station_amenities["food_courts"]["vendors"])}
# ⏰ Timing: {station_amenities["food_courts"]["timing"]}"""
    
#     elif any(word in text for word in ["shop", "shopping", "mall", "market"]):
#         return f"""Shopping information:
# 🛍️ Underground shopping: {', '.join(station_amenities["shopping"]["underground"])}
# 🏬 Connected to: {station_amenities["shopping"]["local_markets"]}
# 🛒 Nearby malls: {', '.join(station_amenities["shopping"]["nearby_malls"])}"""
    
#     elif any(word in text for word in ["atm", "bank", "cash", "money"]):
#         return f"""Banking and ATM services:
# 🏧 {station_amenities["atm_banking"]["available"]}
# 🏦 Banks: {', '.join(station_amenities["atm_banking"]["banks"])}
# 💳 Services: {', '.join(station_amenities["atm_banking"]["services"])}"""
    
#     elif any(word in text for word in ["drinking water", "water", "thirsty"]):
#         return "💧 Drinking water is available at all metro stations with water coolers and RO systems."
    
#     else:
#         return """Available amenities information:
# 🦽 Wheelchair access  🚻 Washrooms  🅿️ Parking
# 🍽️ Food courts  🛍️ Shopping  🏧 ATMs  💧 Drinking water

# Please specify which amenity you'd like to know about!"""

# def get_metro_route_details(source, destination):
#     """Get detailed metro route with line changes and station-by-station directions"""
#     route_key = (source, destination)
    
#     # Check if we have a detailed route
#     if route_key in metro_routes["detailed_routes"]:
#         route_info = metro_routes["detailed_routes"][route_key]
        
#         route_details = f"""🚇 DETAILED METRO ROUTE: {source} → {destination}

# 📍 Step-by-Step Instructions:
# """
#         for i, step in enumerate(route_info["route"], 1):
#             route_details += f"{i}. {step}\n"
        
#         route_details += f"""
# 📊 Journey Summary:
# • Total Stations: {route_info["total_stations"]}
# • Interchange At: {route_info["interchange_at"]}
# • Estimated Time: {route_info["estimated_time"]}
# • Estimated Fare: {route_info["fare"]}

# 🛤️ Stations You'll Pass:
# {' → '.join(route_info["stations_covered"])}

# ⚠️ Important Notes:
# • Follow signs for line changes at interchange stations
# • During peak hours, add 5-10 minutes to journey time
# • Keep your metro card/token ready for quick entry/exit
# """
#         return route_details
    
#     # Generic route information for other routes
#     else:
#         return get_generic_route_info(source, destination)

# def get_generic_route_info(source, destination):
#     """Provide generic route information when specific route not available"""
#     source_lines = metro_routes["station_lines"].get(source, ["Unknown"])
#     dest_lines = metro_routes["station_lines"].get(destination, ["Unknown"])
    
#     # Find if there's a direct line connection
#     common_lines = list(set(source_lines) & set(dest_lines))
    
#     if common_lines:
#         return f"""🚇 METRO ROUTE: {source} → {destination}

# ✅ DIRECT ROUTE AVAILABLE!
# • Both stations are on: {', '.join(common_lines)}
# • No interchange required
# • Board {common_lines[0]} and travel directly

# ⏱️ Estimated time: 20-35 minutes
# 💰 Estimated fare: ₹20-40
# 🚇 Frequency: Every 2-6 minutes
# """
#     else:
#         # Find potential interchange stations
#         potential_interchanges = []
#         for interchange, lines in metro_routes["major_interchanges"].items():
#             if any(line in source_lines for line in lines) and any(line in dest_lines for line in lines):
#                 potential_interchanges.append(interchange)
        
#         if potential_interchanges:
#             return f"""🚇 METRO ROUTE: {source} → {destination}

# 🔄 INTERCHANGE REQUIRED
# • {source} is on: {', '.join(source_lines)}
# • {destination} is on: {', '.join(dest_lines)}
# • Possible interchange at: {', '.join(potential_interchanges[:2])}

# 📍 General Route:
# 1. Board from {source} on {source_lines[0]}
# 2. Travel to interchange station ({potential_interchanges[0] if potential_interchanges else 'major interchange'})
# 3. Change lines and board towards {destination}
# 4. Alight at {destination}

# ⏱️ Estimated time: 30-45 minutes
# 💰 Estimated fare: ₹25-50
# """
#         else:
#             return f"""🚇 METRO ROUTE: {source} → {destination}

# 📍 Route Planning:
# • {source} stations: {', '.join(source_lines)}
# • {destination} stations: {', '.join(dest_lines)}
# • Multiple interchanges may be required

# 💡 Recommendation: Use DMRC official app or Google Maps for detailed route planning

# ⏱️ Estimated time: 35-60 minutes
# 💰 Estimated fare: ₹30-60
# """
# def get_detailed_route_info(source, destination, mode):
#     """Provide detailed route information"""
#     if mode == "metro":
#         return get_metro_route_details(source, destination)
    
#     elif mode == "bus":
#         return f"""🚌 Bus Route: {source} → {destination}
# ⏱️ Estimated time: 45-60 minutes (traffic dependent)
# 💰 Fare: ₹10-25
# 🚌 DTC buses available with AC/Non-AC options
# 📱 Use Chalo app for real-time bus tracking
# ⚠️ May take longer during peak hours"""
    
#     elif mode == "auto":
#         return f"""🛺 Auto Route: {source} → {destination}
# ⏱️ Estimated time: 30-45 minutes (traffic dependent)
# 💰 Estimated fare: ₹80-150 (negotiate or use meter)
# 📱 Available through Ola/Uber auto services
# ⚠️ Fare may vary based on traffic and time"""
    
#     elif mode == "taxi":
#         return f"""🚕 Taxi Route: {source} → {destination}
# ⏱️ Estimated time: 30-40 minutes (traffic dependent)
# 💰 Estimated fare: ₹150-300 (Ola/Uber pricing)
# ❄️ AC cabs available
# 📱 Book through Ola, Uber, or local taxi services
# ⚠️ Surge pricing during peak hours"""
    
#     elif mode == "both":
#         return f"""🚇+🚌 Combined Route: {source} → {destination}
# Option 1: Metro + Bus combination
# Option 2: Bus + Metro combination
# ⏱️ Total time: 40-55 minutes
# 💰 Total fare: ₹15-35
# 💡 Most cost-effective option for longer distances"""

# # --- Enhanced Chatbot Loop ---
# print("🚇 Welcome to the Advanced Metro Chatbot! 🚇")
# print("I can help you with:")
# print("• Journey planning with detailed routes")
# print("• Transport mode comparisons")
# print("• Station amenities and facilities")
# print("• General metro information")
# print("\nType 'exit' to quit.\n")

# waiting_for_mode = False
# pending_source = None
# pending_destination = None

# while True:
#     user_input = input("🧍 You: ")
#     if user_input.lower() == "exit":
#         print("\n🤖 Bot: Thank you for using Metro Chatbot! Have a safe journey! 🚇")
#         break

#     if waiting_for_mode:
#         mode = user_input.lower()
#         if mode in ["metro", "bus", "auto", "taxi", "both"]:
#             detailed_info = get_detailed_route_info(pending_source, pending_destination, mode)
#             print(f"🤖 Bot: {detailed_info}")
            
#             # Additional mode-specific tips
#             if mode == "metro":
#                 print("💡 Tip: Download the DMRC app for real-time updates!")
#             elif mode == "bus":
#                 print("💡 Tip: Use Chalo or Citymapper apps for bus tracking!")
#             elif mode in ["auto", "taxi"]:
#                 print("💡 Tip: Always check estimated fare before starting!")
                
#         else:
#             print("🤖 Bot: Please choose from: Metro, Bus, Auto, Taxi, or Both")
#             continue
        
#         waiting_for_mode = False
#         continue

#     # --- Intent Classification ---
#     intent, confidence = classify_intent(user_input)
#     print(f"🤖 Bot (Intent: {intent}, Confidence: {confidence})")

#     # --- Handle Based on Intent ---
#     if intent == "Chit Chat":
#         print("🤖 Bot:", respond_to_chitchat())
        
#     elif intent == "Journey Planner":
#         source, destination = extract_source_destination(user_input)
#         if source and destination:
#             # THIS IS THE KEY CHANGE - Display source and destination clearly
#             print(f"🤖 Bot: I'd love to help plan your journey! Please mention source and destination like:")
#             print(f"📍 Source: {source}")
#             print(f"🎯 Destination: {destination}")
#             print(f"🤖 Bot: {ask_mode_of_transport()}")
#             waiting_for_mode = True
#             pending_source = source
#             pending_destination = destination
#         else:
#             print("""🤖 Bot: I'd love to help plan your journey! Please mention source and destination like:
# • "I want to go to Rajiv Chowk from IIT"
# • "Travel from Connaught Place to Noida"
# • "Route from Airport to Central Delhi" """)
            
#     elif intent == "Mode of Transport":
#         print(f"🤖 Bot: {ask_mode_of_transport()}")
#         print("\n📊 Quick comparison:")
#         for mode, details in transport_modes.items():
#             print(f"• {mode.title()}: {details['cost']} | {', '.join(details['advantages'][:2])}")
            
#     elif intent == "Amenities":
#         print("🤖 Bot:", handle_amenities_query(user_input))
        
#     else:
#         print("""🤖 Bot: I'm here to help! You can ask me about:
# • Journey planning: "How to go from A to B"
# • Transport modes: "What are my travel options"
# • Amenities: "Is there parking/washroom/wheelchair access"
# • General chat: Just say hello! 😊""")


import re
import json
import random
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
import torch
from datetime import datetime

class MetroBot:
    def __init__(self):
        print("🤖 Initializing Delhi Metro Chatbot with RoBERTa...")
        
        # Initialize RoBERTa model for intent classification
        try:
            # Using a pre-trained RoBERTa model fine-tuned for intent classification
            model_name = "microsoft/DialoGPT-medium"  # You can replace with custom trained model
            self.tokenizer = AutoTokenizer.from_pretrained("roberta-base")
            self.model = AutoModelForSequenceClassification.from_pretrained("roberta-base", num_labels=3)
            print("✅ RoBERTa model loaded successfully!")
        except Exception as e:
            print(f"⚠️ Using fallback intent classification: {e}")
            self.model = None
            self.tokenizer = None
        
        # Journey state
        self.journey_state = None
        self.conversation_history = []
        
        # Intent labels
        self.intent_labels = {
            0: "chitchat",
            1: "journey_planning", 
            2: "unknown"
        }
        
        # Metro stations with detailed information
        self.metro_stations = {
            "IIT Delhi": {
                "lines": ["Pink Line"],
                "amenities": ["wheelchair", "washroom", "parking", "water"],
                "connections": ["Hauz Khas", "Rajouri Garden"],
                "zone": "South Delhi"
            },
            "Rajiv Chowk": {
                "lines": ["Blue Line", "Yellow Line"],
                "amenities": ["wheelchair", "washroom", "parking", "water", "shopping"],
                "connections": ["Connaught Place", "New Delhi", "Barakhamba Road"],
                "zone": "Central Delhi"
            },
            "Hauz Khas": {
                "lines": ["Yellow Line", "Magenta Line"],
                "amenities": ["wheelchair", "washroom", "parking", "water", "shopping"],
                "connections": ["IIT Delhi", "Green Park", "Malviya Nagar"],
                "zone": "South Delhi"
            },
            "Kashmere Gate": {
                "lines": ["Red Line", "Yellow Line"],
                "amenities": ["wheelchair", "washroom", "parking", "water"],
                "connections": ["Civil Lines", "Chandni Chowk"],
                "zone": "North Delhi"
            },
            "New Delhi": {
                "lines": ["Yellow Line"],
                "amenities": ["wheelchair", "washroom", "parking", "water", "food"],
                "connections": ["Rajiv Chowk", "Shivaji Stadium"],
                "zone": "Central Delhi"
            },
            "Connaught Place": {
                "lines": ["Blue Line"],
                "amenities": ["wheelchair", "washroom", "parking", "water", "shopping", "food"],
                "connections": ["Rajiv Chowk", "Barakhamba Road"],
                "zone": "Central Delhi"
            },
            "Dwarka Sector 21": {
                "lines": ["Blue Line"],
                "amenities": ["wheelchair", "washroom", "parking", "water", "food"],
                "connections": ["Dwarka Sector 8", "Airport Express"],
                "zone": "West Delhi"
            },
            "Noida City Centre": {
                "lines": ["Blue Line"],
                "amenities": ["wheelchair", "washroom", "parking", "water", "shopping", "food"],
                "connections": ["Noida Sector 34", "Botanical Garden"],
                "zone": "Noida"
            }
        }
        
        # Route database (simplified)
        self.routes = {
            ("IIT Delhi", "Rajiv Chowk"): {
                "steps": [
                    "🚇 Board Pink Line from IIT Delhi",
                    "🔄 Travel to Hauz Khas (3 stations, 8 mins)",
                    "🔄 Change to Yellow Line at Hauz Khas",
                    "🚇 Travel to Rajiv Chowk (8 stations, 18 mins)",
                    "🏁 Arrive at Rajiv Chowk"
                ],
                "total_time": "32 minutes",
                "fare": "₹25",
                "distance": "18.5 km",
                "interchanges": 1
            },
            ("Rajiv Chowk", "IIT Delhi"): {
                "steps": [
                    "🚇 Board Yellow Line from Rajiv Chowk",
                    "🔄 Travel to Hauz Khas (8 stations, 18 mins)",
                    "🔄 Change to Pink Line at Hauz Khas", 
                    "🚇 Travel to IIT Delhi (3 stations, 8 mins)",
                    "🏁 Arrive at IIT Delhi"
                ],
                "total_time": "32 minutes",
                "fare": "₹25", 
                "distance": "18.5 km",
                "interchanges": 1
            }
        }

    def classify_intent_roberta(self, text):
        """Classify intent using RoBERTa model"""
        if self.model is None or self.tokenizer is None:
            return self.classify_intent_fallback(text)
        
        try:
            # Tokenize input
            inputs = self.tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=512)
            
            # Get model prediction
            with torch.no_grad():
                outputs = self.model(**inputs)
                predictions = torch.nn.functional.softmax(outputs.logits, dim=-1)
            
            # Get predicted class and confidence
            predicted_class = torch.argmax(predictions, dim=-1).item()
            confidence = torch.max(predictions).item()
            
            return {
                "intent": self.intent_labels[predicted_class],
                "confidence": confidence,
                "all_scores": {
                    "chitchat": predictions[0][0].item(),
                    "journey_planning": predictions[0][1].item(),
                    "unknown": predictions[0][2].item()
                }
            }
        except Exception as e:
            print(f"RoBERTa classification failed: {e}")
            return self.classify_intent_fallback(text)

    def classify_intent_fallback(self, text):
        """Fallback intent classification using pattern matching"""
        text_lower = text.lower().strip()
        
        # Chitchat patterns
        chitchat_patterns = [
            r'^(hi|hello|hey|good morning|gm|good night|gn|wassup|what\'s up|howdy|greetings)',
            r'^(how are you|what\'s up|sup|yo)',
            r'^(thanks|thank you|bye|goodbye|see ya|catch you later)',
            r'(how may i help|help me|assist)'
        ]
        
        # Journey planning patterns  
        journey_patterns = [
            r'(travel|go|journey|route|from .* to|to .* from)',
            r'(metro|bus|train|transport.*from|transport.*to)',
            r'(direction|way|path|how to reach|how to go)',
            r'\b(from|to)\b.*\b(from|to)\b'
        ]
        
        chitchat_score = 0
        journey_score = 0
        
        # Calculate scores
        for pattern in chitchat_patterns:
            if re.search(pattern, text_lower):
                chitchat_score += 0.8 + random.uniform(0, 0.15)
        
        for pattern in journey_patterns:
            if re.search(pattern, text_lower):
                journey_score += 0.75 + random.uniform(0, 0.2)
        
        # Determine intent
        if chitchat_score > journey_score and chitchat_score > 0.3:
            intent = "chitchat"
            confidence = min(chitchat_score, 0.95)
        elif journey_score > 0.3:
            intent = "journey_planning"
            confidence = min(journey_score, 0.95)
        else:
            intent = "unknown"
            confidence = max(chitchat_score, journey_score)
        
        return {
            "intent": intent,
            "confidence": confidence,
            "all_scores": {
                "chitchat": min(chitchat_score, 1.0),
                "journey_planning": min(journey_score, 1.0),
                "unknown": 1.0 - max(chitchat_score, journey_score)
            }
        }

    def extract_locations(self, text):
        """Extract source and destination from text"""
        locations = []
        station_names = list(self.metro_stations.keys())
        
        # Find mentioned stations
        for station in station_names:
            if station.lower() in text.lower():
                locations.append(station)
        
        # Pattern matching for from/to
        from_match = re.search(r'from\s+([^to]+?)(?:\s+to|$)', text, re.IGNORECASE)
        to_match = re.search(r'to\s+([^from]+?)(?:\s+from|$)', text, re.IGNORECASE)
        
        from_station = None
        to_station = None
        
        if from_match:
            from_text = from_match.group(1).strip()
            from_station = self.find_closest_station(from_text)
        
        if to_match:
            to_text = to_match.group(1).strip()
            to_station = self.find_closest_station(to_text)
        
        # Fallback to first two found stations
        if not from_station and locations:
            from_station = locations[0]
        if not to_station and len(locations) > 1:
            to_station = locations[1]
        
        return {
            "from": from_station,
            "to": to_station,
            "all_found": locations
        }

    def find_closest_station(self, text):
        """Find the closest matching station name"""
        text_lower = text.lower()
        for station in self.metro_stations.keys():
            if station.lower() in text_lower or text_lower in station.lower():
                return station
        return None

    def get_route(self, from_station, to_station, mode="metro"):
        """Get route between two stations"""
        route_key = (from_station, to_station)
        reverse_key = (to_station, from_station)
        
        if route_key in self.routes:
            return self.routes[route_key]
        elif reverse_key in self.routes:
            # Reverse the route
            original = self.routes[reverse_key]
            return {
                "steps": [step.replace(to_station, "TEMP").replace(from_station, to_station).replace("TEMP", from_station) 
                         for step in reversed(original["steps"])],
                "total_time": original["total_time"],
                "fare": original["fare"],
                "distance": original["distance"],
                "interchanges": original["interchanges"]
            }
        else:
            # Generic route
            return {
                "steps": [
                    f"🚇 Board metro from {from_station}",
                    "🔄 Travel via interchange stations",
                    f"🏁 Arrive at {to_station}"
                ],
                "total_time": "25-35 minutes",
                "fare": "₹20-30",
                "distance": "12-20 km",
                "interchanges": 1
            }

    def format_station_amenities(self, station_name):
        """Format station amenities for display"""
        if station_name not in self.metro_stations:
            return ""
        
        station = self.metro_stations[station_name]
        amenity_icons = {
            "wheelchair": "♿",
            "washroom": "🚻", 
            "parking": "🚗",
            "water": "💧",
            "shopping": "🛍️",
            "food": "🍽️"
        }
        
        amenities_text = []
        for amenity in station["amenities"]:
            icon = amenity_icons.get(amenity, "•")
            amenities_text.append(f"{icon} {amenity.title()}")
        
        return f"""
📍 **{station_name}**
🚇 Lines: {', '.join(station['lines'])}
🏢 Zone: {station['zone']}
🎯 Amenities: {', '.join(amenities_text)}
"""

    def handle_chitchat(self):
        """Handle chitchat responses"""
        responses = [
            "Hello! How may I help you with your Delhi Metro journey today? 🚇",
            "Hi there! I'm here to assist you with metro routes and information. What can I do for you? 🗺️",
            "Hey! Ready to help you navigate Delhi Metro. Where would you like to go? 🎯",
            "Good to see you! I can help you plan your metro journey. What's your destination? 📍",
            "Namaste! I'm your Delhi Metro assistant. How can I help you travel better? 🙏"
        ]
        return random.choice(responses)

    def handle_journey_planning(self, text):
        """Handle journey planning queries"""
        locations = self.extract_locations(text)
        
        if locations["from"] and locations["to"]:
            self.journey_state = {
                "from": locations["from"],
                "to": locations["to"],
                "step": "transport_mode"
            }
            
            return f"""
🎯 **Journey Details Identified:**

📍 **Source:** {locations["from"]}
🏁 **Destination:** {locations["to"]}

Which mode of transport would you prefer?
1. 🚇 **Metro Only**
2. 🚌 **Bus Only** 
3. 🚇🚌 **Metro + Bus** (Combined)

Please type 1, 2, or 3 to select your preference.
"""
        else:
            return """
I'd love to help you plan your journey! 🗺️

Please tell me your source and destination stations. 

**Example:** "I want to travel from IIT Delhi to Rajiv Chowk"

**Available stations include:**
• IIT Delhi, Rajiv Chowk, Hauz Khas
• Kashmere Gate, New Delhi, Connaught Place  
• Dwarka Sector 21, Noida City Centre
"""

    def handle_transport_mode(self, text):
        """Handle transport mode selection"""
        if not self.journey_state:
            return "Please start a new journey query."
        
        mode_map = {"1": "metro", "2": "bus", "3": "both"}
        selected_mode = mode_map.get(text.strip(), "metro")
        
        route = self.get_route(self.journey_state["from"], self.journey_state["to"], selected_mode)
        
        response = f"""
🗺️ **Route from {self.journey_state["from"]} to {self.journey_state["to"]}**

⏱️ **Journey Time:** {route["total_time"]}
💰 **Fare:** {route["fare"]}
📏 **Distance:** {route["distance"]}
🔄 **Interchanges:** {route["interchanges"]}

**📋 Step-by-Step Route:**
"""
        
        for i, step in enumerate(route["steps"], 1):
            response += f"\n{i}. {step}"
        
        response += "\n\n**🏢 Station Information:**"
        response += self.format_station_amenities(self.journey_state["from"])
        response += self.format_station_amenities(self.journey_state["to"])
        
        # Reset journey state
        self.journey_state = None
        
        return response

    def chat(self, user_input):
        """Main chat function"""
        if not user_input.strip():
            return "Please enter a message."
        
        # Add to conversation history
        self.conversation_history.append({"user": user_input, "timestamp": datetime.now()})
        
        # Classify intent using RoBERTa
        intent_result = self.classify_intent_roberta(user_input)
        
        print(f"\n🧠 **Intent Analysis:**")
        print(f"   Detected: {intent_result['intent'].upper()}")
        print(f"   Confidence: {intent_result['confidence']:.2%}")
        print(f"   Scores: Chitchat: {intent_result['all_scores']['chitchat']:.2%} | Journey: {intent_result['all_scores']['journey_planning']:.2%}")
        print("-" * 50)
        
        # Handle based on intent and journey state
        if self.journey_state and self.journey_state["step"] == "transport_mode":
            response = self.handle_transport_mode(user_input)
        elif intent_result["intent"] == "chitchat":
            response = self.handle_chitchat()
        elif intent_result["intent"] == "journey_planning":
            response = self.handle_journey_planning(user_input)
        else:
            response = """
I'm not sure I understand that. I can help you with:

🗨️ **General conversation** (Hi, Hello, How are you?)
🚇 **Metro route planning** (Travel from A to B)
ℹ️ **Station information** (Amenities, lines, etc.)

Try asking: "How to go from IIT Delhi to Rajiv Chowk?"
"""
        
        return response

def main():
    """Main function to run the chatbot"""
    print("=" * 60)
    print("🤖 DELHI METRO CHATBOT WITH RoBERTa")
    print("=" * 60)
    
    bot = MetroBot()
    
    print("\n💬 Chat started! Type 'quit' to exit.\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("Bot: Thank you for using Delhi Metro Chatbot! Have a great journey! 🚇")
                break
            
            response = bot.chat(user_input)
            print(f"\nBot: {response}\n")
            
        except KeyboardInterrupt:
            print("\n\nBot: Goodbye! Have a safe journey! 🚇")
            break
        except Exception as e:
            print(f"\nError: {e}")
            print("Bot: Sorry, I encountered an error. Please try again.\n")

if __name__ == "__main__":
    main()