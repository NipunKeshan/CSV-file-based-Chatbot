#!/usr/bin/env python3
"""
Employee Data Chatbot - Command Line Version
"""

import os
import pandas as pd
import openai
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def load_csv_data(file_path):
    """Load and display CSV data."""
    try:
        data = pd.read_csv(file_path)
        print(f"✅ Successfully loaded CSV: {file_path}")
        print(f"📊 Dataset shape: {data.shape[0]} rows, {data.shape[1]} columns")
        print(f"📋 Columns: {', '.join(data.columns.tolist())}")
        print("\n📖 Complete Dataset:")
        print(data.to_string(index=False))
        print("\n" + "="*70)
        return data
    except Exception as e:
        print(f"❌ Error loading CSV: {e}")
        return None


def create_full_data_context(data):
    """Create full data context for AI analysis."""
    context_parts = []
    
    # Basic dataset information
    context_parts.append(f"Dataset Information:")
    context_parts.append(f"- Total rows: {data.shape[0]}")
    context_parts.append(f"- Total columns: {data.shape[1]}")
    context_parts.append(f"- Columns: {', '.join(data.columns.tolist())}")
    
    # Data types
    context_parts.append(f"\nColumn Data Types:")
    for col, dtype in data.dtypes.items():
        context_parts.append(f"- {col}: {dtype}")
    
    # Complete dataset
    context_parts.append(f"\nComplete Dataset:")
    context_parts.append(data.to_string(index=False))
    
    return "\n".join(context_parts)


def ask_openai(question, data_context, api_key):
    """Ask OpenAI a question about the data."""
    client = openai.OpenAI(api_key=api_key)
    
    system_prompt = f"""You are a helpful data analyst assistant. You have access to a complete CSV dataset with the following information:

{data_context}

Please answer questions about this data accurately and helpfully. You have access to the complete dataset, so you can perform precise calculations, counts, and analysis. When answering:

1. Use the actual data values to provide specific answers
2. Perform exact calculations when needed
3. Reference specific rows or entries when relevant
4. Provide insights based on the complete dataset
5. If doing calculations, show your work

Be specific and accurate in your answers since you have the complete data."""
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ],
            max_tokens=1500,
            temperature=0.1
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        return f"Error: {e}"


def main():
    """Main function for command-line interface."""
    print("🤖 Employee Data Chatbot - Command Line Version")
    print("="*50)
    
    # Get API key from environment
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ OpenAI API key not found!")
        print("Please check your .env file and make sure OPENAI_API_KEY is set.")
        return
    
    print("✅ OpenAI API key loaded from .env file")
    
    # Load the sample data
    csv_path = "sample_data.csv"
    if not os.path.exists(csv_path):
        print(f"❌ File not found: {csv_path}")
        return
    
    # Load data
    data = load_csv_data(csv_path)
    if data is None:
        return
    
    # Create full data context
    data_context = create_full_data_context(data)
    
    print("\n💬 You can now ask questions about the employee data!")
    print("📝 Example questions:")
    print("  • How many employees are in each department?")
    print("  • What's the average salary by department?")
    print("  • Who are the highest paid employees?")
    print("  • Which cities have the most employees?")
    print("\nType 'quit' to exit\n")
    
    while True:
        question = input("❓ Your question: ").strip()
        
        if question.lower() in ['quit', 'exit', 'q']:
            print("👋 Goodbye!")
            break
        
        if not question:
            continue
        
        print("\n🤔 Analyzing the data...")
        answer = ask_openai(question, data_context, api_key)
        print(f"\n🤖 Answer:\n{answer}\n")
        print("-" * 70)


if __name__ == "__main__":
    main()
