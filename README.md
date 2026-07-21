# ai-stock-price-analysis
AI-powered dashboard and analysis for stock. Built with Streamlit, Yahoo Finance, and Groq Llama models.

# AI Stock Insights

A stock analysis dashboard that uses market data, company news, and AI models to provide stock information and visualizations.

## Installation

### Run Locally

Create an environment:

```bash
conda create --name deployai python=3.12
```

Activate it:

```bash
conda activate deployai
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Environment Variables

Before running the application, create a `.env` file in the project folder and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here

Run the application:

```bash
streamlit run app.py
```

The dashboard will open in your browser

