# Create comprehensive training data for RoBERTa fine-tuning

import pandas as pd
import json

# Expanded training data - you should have at least 50-100 examples per intent
training_data = [
    # Chit Chat (label 0) - Casual conversation
    ("hello, how are you today", 0), ("hi", 0), ("hey there", 0), ("good morning", 0), 
    ("good afternoon", 0), ("good evening", 0), ("how are you", 0),
    ("what's up", 0), ("how's it going", 0), ("nice to meet you", 0),
    ("thanks", 0), ("thank you", 0), ("goodbye", 0), ("bye", 0),
    ("see you later", 0), ("have a good day", 0), ("take care", 0),
    ("nice weather today", 0), ("how was your day", 0), ("great", 0),
    ("awesome", 0), ("cool", 0), ("okay", 0), ("fine", 0),
    ("not bad", 0), ("pretty good", 0), ("alright", 0), ("perfect", 0),
    
    # Journey Planner (label 1) - Route planning queries
    ("go to airport from downtown", 1), ("from home to office", 1),
    ("I want to travel from A to B", 1), ("route from station X to Y", 1),
    ("how to reach destination", 1), ("directions please", 1),
    ("find route to mall", 1), ("best path to university", 1),
    ("how do I get to the hospital", 1), ("route to central park", 1),
    ("I need to go from delhi to gurgaon", 1), ("travel from noida to cp", 1),
    ("show me way to airport", 1), ("quickest route to office", 1),
    ("path from home to market", 1), ("directions to railway station", 1),
    ("how to reach metro station", 1), ("route planning help", 1),
    ("I want to go somewhere", 1), ("travel guidance needed", 1),
    ("plan my journey", 1), ("find the way", 1), ("navigation help", 1),
    ("route suggestion", 1), ("travel route", 1), ("journey planning", 1),
    ("from point A to point B", 1), ("shortest path", 1),
    
    # Mode of Transport (label 2) - Transportation preferences
    ("which transport should I use", 2), ("metro or bus", 2),
    ("how should I travel", 2), ("best way to commute", 2),
    ("transportation options", 2), ("travel mode", 2),
    ("should I take metro", 2), ("is bus better", 2),
    ("what's the fastest transport", 2), ("cheapest way to travel", 2),
    ("metro vs bus", 2), ("public transport options", 2),
    ("how to commute", 2), ("transport recommendation", 2),
    ("best transport mode", 2), ("travel options", 2),
    ("metro timings", 2), ("bus schedule", 2), ("transport info", 2),
    ("which is faster metro or bus", 2), ("transport comparison", 2),
    ("commute options", 2), ("travel by metro", 2), ("go by bus", 2),
    ("public transport", 2), ("mass transit", 2), ("city transport", 2),
    
    # Amenities (label 3) - Station facilities and accessibility
    ("is there wheelchair access", 3), ("washroom facilities", 3),
    ("parking available", 3), ("drinking water", 3),
    ("amenities at station", 3), ("facilities available", 3),
    ("elevator access", 3), ("disabled friendly", 3),
    ("restroom location", 3), ("toilet facilities", 3),
    ("car parking", 3), ("bike parking", 3), ("parking space", 3),
    ("water fountain", 3), ("food court", 3), ("restaurants", 3),
    ("ATM available", 3), ("wifi facility", 3), ("charging point", 3),
    ("accessibility features", 3), ("barrier free access", 3),
    ("escalator available", 3), ("lift facility", 3),
    ("station amenities", 3), ("services available", 3),
    ("help desk", 3), ("information center", 3), ("lost and found", 3),
    ("waiting area", 3), ("seating arrangement", 3)
]

# Convert to DataFrame for easier handling
df = pd.DataFrame(training_data, columns=['text', 'label'])

# Save to CSV
df.to_csv('intent_training_data.csv', index=False)

# Print data distribution
print("Data Distribution:")
print(df['label'].value_counts())
print(f"\nTotal samples: {len(df)}")

# Label mapping
label_names = {0: "Chit Chat", 1: "Journey Planner", 2: "Mode of Transport", 3: "Amenities"}
for label, name in label_names.items():
    count = (df['label'] == label).sum()
    print(f"{name}: {count} samples")

print("\n✅ Training data prepared and saved to 'intent_training_data.csv'")
print("💡 TIP: Add more examples to each category for better performance!")