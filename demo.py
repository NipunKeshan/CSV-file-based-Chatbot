#!/usr/bin/env python3
"""
Demo script showing how to use the CSV Chatbot programmatically
"""

import pandas as pd
from main import CSVChatbot
import os


def demo_chatbot():
    """Demonstrate the chatbot functionality."""
    print("🤖 CSV Chatbot Demo")
    print("=" * 30)
    
    # Note: Replace with your actual OpenAI API key
    api_key = "your-openai-api-key-here"
    
    if api_key == "your-openai-api-key-here":
        print("⚠️  Please set your OpenAI API key in this script or use the interactive version")
        print("   You can run: python chatbot_cli.py for interactive mode")
        return
    
    # Initialize chatbot
    chatbot = CSVChatbot(api_key)
    
    # Load sample data
    if chatbot.load_csv("sample_data.csv"):
        print("✅ Sample data loaded successfully!")
        
        # Demo questions
        demo_questions = [
            "How many employees are in the dataset?",
            "What's the average salary by department?", 
            "Which department has the highest paid employees?",
            "What's the age distribution in the company?",
            "How does experience correlate with salary?"
        ]
        
        print("\n🔍 Asking demo questions:\n")
        
        for i, question in enumerate(demo_questions, 1):
            print(f"Q{i}: {question}")
            answer = chatbot.ask_question(question)
            print(f"A{i}: {answer}\n")
            print("-" * 50)
    
    else:
        print("❌ Failed to load sample data")


if __name__ == "__main__":
    demo_chatbot()
