#!/usr/bin/env python3
"""
CSV Chatbot - A chatbot that answers questions from CSV datasets using OpenAI API
"""

import os
import pandas as pd
import openai
from typing import Optional, Dict, Any
import streamlit as st
from pathlib import Path
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class CSVChatbot:
    """A chatbot that can answer questions about CSV data using OpenAI."""
    
    def __init__(self, api_key: str):
        """Initialize the chatbot with OpenAI API key."""
        self.client = openai.OpenAI(api_key=api_key)
        self.data = None
        self.data_summary = ""
        self.csv_file_path = None
    
    def load_csv(self, file_path: str) -> bool:
        """Load CSV data and prepare it for the AI."""
        try:
            self.csv_file_path = file_path
            self.data = pd.read_csv(file_path)
            return True
        except Exception as e:
            st.error(f"Error loading CSV: {str(e)}")
            return False
    
    def _create_data_context(self) -> str:
        """Create the full data context for the AI."""
        if self.data is None:
            return ""
        
        context_parts = []
        
        # Basic dataset information
        context_parts.append(f"Dataset Information:")
        context_parts.append(f"- Total rows: {self.data.shape[0]}")
        context_parts.append(f"- Total columns: {self.data.shape[1]}")
        context_parts.append(f"- Columns: {', '.join(self.data.columns.tolist())}")
        
        # Data types
        context_parts.append(f"\nColumn Data Types:")
        for col, dtype in self.data.dtypes.items():
            context_parts.append(f"- {col}: {dtype}")
        
        # Complete dataset
        context_parts.append(f"\nComplete Dataset:")
        context_parts.append(self.data.to_string(index=False))
        
        return "\n".join(context_parts)
    
    def ask_question(self, question: str) -> str:
        """Ask a question about the CSV data and get an AI-powered response."""
        if self.data is None:
            return "Please load a CSV file first."
        
        # Create the system prompt with full data context
        data_context = self._create_data_context()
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
            response = self.client.chat.completions.create(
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
            return f"Error getting response from OpenAI: {str(e)}"


def main():
    """Main Streamlit application."""
    st.set_page_config(
        page_title="CSV Chatbot",
        page_icon="🤖",
        layout="wide"
    )
    
    st.title("🤖 Employee Data Chatbot")
    st.markdown("Ask questions about the employee dataset using AI!")
    
    # Load API key from environment
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        st.error("❌ OpenAI API key not found! Please check your .env file.")
        st.markdown("""
        ### Setup Instructions:
        1. Make sure you have a `.env` file in the project root
        2. Add your OpenAI API key: `OPENAI_API_KEY=your_api_key_here`
        3. Restart the application
        """)
        return
    
    # Initialize chatbot
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = CSVChatbot(api_key)
        
        # Automatically load the sample data
        if st.session_state.chatbot.load_csv("sample_data.csv"):
            st.success("✅ Employee dataset loaded successfully!")
        else:
            st.error("❌ Failed to load sample_data.csv")
            return
    
    # Show data preview in sidebar
    with st.sidebar:
        st.header("📊 Dataset Information")
        if st.session_state.chatbot.data is not None:
            st.write(f"**Rows:** {st.session_state.chatbot.data.shape[0]}")
            st.write(f"**Columns:** {st.session_state.chatbot.data.shape[1]}")
            st.write("**Columns:**")
            for col in st.session_state.chatbot.data.columns:
                st.write(f"• {col}")
            
            with st.expander("📋 View Full Dataset"):
                st.dataframe(st.session_state.chatbot.data)
    
    # Main chat interface
    st.header("💬 Ask Questions About the Employee Data")
    
    # Initialize chat history
    if 'messages' not in st.session_state:
        st.session_state.messages = []
        # Add welcome message
        welcome_msg = """👋 Welcome! I can help you analyze the employee dataset. Here are some example questions you can ask:

• "How many employees are in each department?"
• "What's the average salary by department?"
• "Who are the highest paid employees?"
• "What's the relationship between experience and salary?"
• "Which cities have the most employees?"
• "Show me employees with more than 5 years experience"

What would you like to know about the data?"""
        st.session_state.messages.append({"role": "assistant", "content": welcome_msg})
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask a question about the employee data..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get bot response
        with st.chat_message("assistant"):
            with st.spinner("Analyzing the data..."):
                response = st.session_state.chatbot.ask_question(prompt)
            st.markdown(response)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})


if __name__ == "__main__":
    main()
