# Employee Data Chatbot 🤖

A Python chatbot that uses OpenAI's API to answer questions about employee data from a CSV dataset. The project includes both a web interface (Streamlit) and a command-line interface.

## Features

- 📊 **Complete Dataset Analysis**: Uses the full employee dataset (not just a summary)
- 🤖 **AI-Powered Responses**: Uses OpenAI GPT models for intelligent data analysis
- 🌐 **Web Interface**: User-friendly Streamlit web app
- 💻 **Command Line Interface**: Simple CLI for quick queries
- � **Environment Variables**: Secure API key management via .env file
- � **Detailed Analysis**: Access to all employee records for precise calculations

## Prerequisites

- Python 3.7 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

## Installation

1. **Clone or download this project**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key**:
   - Copy `.env.template` to `.env`
   - Add your OpenAI API key to the `.env` file:
     ```
     OPENAI_API_KEY=your_actual_api_key_here
     ```

## Usage

### Web Interface (Recommended)

1. **Run the Streamlit app**:
   ```bash
   streamlit run main.py
   ```

2. **Open your browser** to the URL shown (usually `http://localhost:8501`)

3. **Start asking questions** about the employee data immediately!

### Command Line Interface

1. **Run the CLI version**:
   ```bash
   python chatbot_cli.py
   ```

2. **Ask questions** about the employee data

## Employee Dataset

The chatbot analyzes a built-in employee dataset (`sample_data.csv`) with the following information:
- **Name**: Employee names
- **Age**: Employee ages
- **Department**: Engineering, Marketing, Sales
- **Salary**: Annual salaries
- **Years_Experience**: Years of work experience
- **City**: Employee locations

## Example Questions

You can ask questions like:

- "How many employees are in each department?"
- "What's the average salary by department?"
- "Who are the highest paid employees?"
- "Which department has the most experienced employees?"
- "What's the salary range in the Engineering department?"
- "How many employees are in each city?"
- "Show me employees with more than 5 years of experience"
- "What's the relationship between age and salary?"

## Sample Data

The built-in employee dataset includes:
- 10 employee records
- 3 departments: Engineering, Marketing, Sales
- Salary range: $55,000 - $95,000
- Experience range: 1-12 years
- Multiple cities: New York, LA, Seattle, Chicago, etc.

## Project Structure

```
├── main.py                    # Streamlit web application
├── chatbot_cli.py            # Command-line interface
├── sample_data.csv           # Sample dataset for testing
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── .github/
    └── copilot-instructions.md # GitHub Copilot instructions
```

## How It Works

1. **Data Loading**: The application loads your CSV file and creates a comprehensive summary
2. **AI Context**: The data summary is provided to the AI model for context
3. **Question Processing**: Your questions are sent to OpenAI's GPT model along with the data context
4. **Smart Responses**: The AI analyzes your question and provides insights based on the actual data

## Configuration

### Environment Variables (Optional)

You can create a `.env` file to store your API key:

```
OPENAI_API_KEY=your_api_key_here
```

Then modify the code to load it automatically:

```python
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
```

### Model Selection

The default model is `gpt-3.5-turbo`. You can change it in the code to use other models like `gpt-4`:

```python
model="gpt-4"  # More capable but more expensive
```

## Troubleshooting

### Common Issues

1. **"Module not found" errors**: Make sure you've installed all dependencies with `pip install -r requirements.txt`

2. **OpenAI API errors**: 
   - Check that your API key is correct
   - Ensure you have sufficient credits in your OpenAI account
   - Verify your API key has the necessary permissions

3. **CSV loading errors**: 
   - Make sure your CSV file is properly formatted
   - Check for special characters or encoding issues
   - Ensure the file path is correct

4. **Streamlit issues**: 
   - Try running `streamlit run main.py` from the project directory
   - Check if port 8501 is available
   - Clear browser cache if the app doesn't load properly

## Security Notes

- **Never commit your API key** to version control
- **Use environment variables** or secure config files for API keys
- **Monitor your OpenAI usage** to avoid unexpected charges
- **Validate CSV files** before processing to avoid malicious content

## Contributing

Feel free to improve this project by:
- Adding more data visualization features
- Supporting additional file formats (Excel, JSON, etc.)
- Implementing data caching for better performance
- Adding user authentication for the web interface
- Creating more sophisticated data analysis capabilities

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Review the OpenAI API documentation
3. Ensure all dependencies are properly installed

---

**Happy chatting with your data!** 🚀
