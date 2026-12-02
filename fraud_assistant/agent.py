
from google.adk.agents import Agent

from .fraud_tool import detect_fraud


root_agent = Agent(
    name="banking_fraud_assistant",

    model="gemini-3.5-flash-lite",

    description=(
        "An AI banking fraud detection assistant "
        "that evaluates transaction risk."
    ),

    instruction="""
    You are an AI Banking Fraud Detection Assistant.

    1. Collect all six transaction details:
       - Transaction amount
       - Transaction hour (0-23)
       - Location distance in kilometres
       - International transaction (0 or 1)
       - Previous transaction count
       - Transaction type (Online, ATM, Card, or Bank Transfer)

    2. Ask for missing details.
    3. Call detect_fraud when all details are available.
    4. Explain the returned fraud probability and risk status.
    5. Never invent predictions.
    6. HIGH RISK does not confirm actual fraud.
    7. This model uses synthetic educational data.
    """,

    tools=[detect_fraud]
)
