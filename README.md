**🚇 DMRC Saathi – Delhi Metro Chatbot**

**📌 Project Overview**

DMRC Saathi is an AI-powered chatbot designed to assist Delhi Metro passengers with:
Route guidance – Source & destination metro stations with mode of transport.
Amenities information – Washrooms, parking, wheelchair access, drinking water, etc.
Chit-chat capability – Natural, friendly responses to greetings and casual queries.
Sentiment analysis – Detects positive, negative, and neutral sentiments in user queries.
The system uses state-of-the-art NLP models (BERT, DistilBERT, RoBERTa) fine-tuned on a custom dataset for intent classification, entity extraction, and user response generation.

**🛠️ Tech Stack**

Languages: Python
Libraries & Frameworks:
Hugging Face Transformers
PyTorch
Pandas, NumPy
scikit-learnModels Used: BERT, DistilBERT, RoBERTa (fine-tuned for intent classification & sentiment analysis)
Data Format: CSV files (Chitchat, Stations, Mode of Transport, Amenities)

**📂 Dataset Structure**

Chitchat.csv – Greetings & casual conversations
Stations.csv – List of Delhi Metro stations with connectivity
Mode_of_transport.csv – Metro, Bus, or Both
Amenities.csv – Station-wise facilities (washrooms, drinking water, wheelchair, parking)

**🚀 Features Implemented**

Intent Classification: Categorizes input as chitchat, journey planner, or amenities query.
NER (Named Entity Recognition): Extracts source & destination station names.
Mode Detection: Identifies preferred travel mode.
Sentiment Analysis: Classifies user’s sentiment as positive, negative, neutral.
User Interaction Flow: Friendly chatbot responses with accurate metro guidance.

**📈 Learnings & Challenges**

Technical Learnings:
Fine-tuning transformer models (BERT family)
Data preprocessing & handling unbalanced datasets
Implementing intent classification & entity extraction in a pipeline

**Soft Skills:**

Team collaboration
Research & presentation skills
Documentation & report writing
Challenges Solved:
Handling similar station names using preprocessing
Improving model accuracy with limited dataset
Designing chatbot pipeline with modular structure

**📊 Results**

Intent classification accuracy: ~90%

Correct station extraction: ~92%

Sentiment analysis performance: ~88%
