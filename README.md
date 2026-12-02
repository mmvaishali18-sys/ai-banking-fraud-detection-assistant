AI Banking Fraud Detection Assistant
An AI-powered banking fraud detection prototype built using Python, Scikit-learn, Google Agent Development Kit (ADK), and Gemini.
The project combines machine learning-based fraud prediction with a conversational AI assistant to evaluate banking transactions and explain their risk status.
Project Overview
The system uses a Random Forest classification model to predict the probability of a banking transaction being fraudulent.
Gemini, through Google ADK, interacts with users and calls the Python fraud detection function to retrieve predictions and explain the results.
Architecture
             User
              |
              v
       Gemini AI Assistant
          (Google ADK)
              |
              v
       Python FunctionTool
         detect_fraud()
              |
              v
      Data Preprocessing
       (Pandas Encoding)
              |
              v
       Random Forest Model
         (Scikit-learn)
              |
              v
       Fraud Probability
              |
              v
       Risk Classification
        HIGH RISK / LOW RISK
Technology Stack
Technology	Purpose
Python	Application development
Pandas & NumPy	Data preparation
Scikit-learn	Random Forest model
Joblib	Model persistence
Google ADK	AI agent development
Gemini	Conversational AI
JupyterLab	Model development
VS Code	Application development
Machine Learning Model
A synthetic banking transaction dataset containing 10,000 records was created.
* 9,500 legitimate transactions
* 500 fraudulent transactions
Input Features
1. Transaction amount
2. Transaction hour
3. Transaction type
4. Location distance
5. International transaction indicator
6. Previous transaction count
Transaction type is one-hot encoded, resulting in nine model input features.
Model Configuration
* Algorithm: Random Forest Classifier
* Number of decision trees: 100
* Class balancing: balanced
* Prediction threshold: 0.30
Model Evaluation
The model was evaluated using a separate test dataset of 2,000 transactions.
At a fraud prediction threshold of 0.30:
Metric	Result
Fraud precision	0.16
Fraud recall	0.28
Fraud F1-score	0.20
Accuracy	0.89
ROC-AUC at the original 0.50 threshold: approximately 0.715.
The threshold adjustment increased fraud recall from 0.15 to 0.28, while also increasing false positives.
This demonstrates the precision-recall trade-off in imbalanced fraud classification.
Project Structure
ai-banking-fraud-detection-assistant/
│
├── .env.example
├── .gitignore
├── .vscode/
│   └── settings.json
├── requirements.txt
│
└── fraud_assistant/
    ├── __init__.py
    ├── agent.py
    ├── fraud_tool.py
    ├── model_loader.py
    └── fraud_detection_model.pkl
Setup and Installation
1. Clone the repository
git clone https://github.com/mmvaishali18-sys/ai-banking-fraud-detection-assistant.git

cd ai-banking-fraud-detection-assistant
2. Create a virtual environment
python3 -m venv .venv

source .venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
4. Configure your Gemini API key
Create your local environment file:
cp .env.example .env
Open .env and add your own Google AI API key:
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=your_actual_api_key_here
Never commit or share your actual API key.
5. Start the ADK Web interface
From the project root directory, run:
adk web
Open:
http://localhost:8000
Select banking_fraud_assistant and start evaluating transactions.
Sample Transaction Tests
Test 1: High-risk transaction
Input:
* Amount: ₹150,000
* Transaction hour: 2 AM
* Location distance: 4,000 km
* International: Yes
* Previous transactions: 18
* Type: Online
Model output:
Fraud Probability: 55%
Risk Status: HIGH RISK
Threshold: 30%
Test 2: Low-risk transaction
Input:
* Amount: ₹2,000
* Transaction hour: 2 PM
* Location distance: 5 km
* International: No
* Previous transactions: 2
* Type: Card
Model output:
Fraud Probability: 7%
Risk Status: LOW RISK
Threshold: 30%
Key Learning Outcomes
* Building a synthetic dataset for imbalanced classification
* Training and evaluating a Random Forest model
* Understanding precision, recall, F1-score and ROC-AUC
* Saving and loading machine learning models
* Exposing Python functions as Google ADK tools
* Integrating Gemini with a machine learning application
* Building a conversational AI assistant using function calling
Limitations
This is an educational prototype developed using synthetic banking transaction data.
Its predictions are not validated against real-world banking transactions and must not be used for actual financial decisions. A LOW RISK classification does not guarantee that a transaction is safe, and a HIGH RISK classification does not confirm fraud.
Author
Developed as a hands-on project exploring the integration of Machine Learning, conversational AI, and Google ADK.
Technologies: Python | Machine Learning | Random Forest | Google ADK | Gemini | AI Agents
