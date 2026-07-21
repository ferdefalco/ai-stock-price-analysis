
# App for real-time day trading analytics with AI agents, Groq, Llama

# Imports
import re
import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px
from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo
from dotenv import load_dotenv

# Load Groq API key
load_dotenv()

#----- Analytics -------#

@st.cache_data(ttl=3600)
def extract_data(ticker, period="6mo"):
    stock = yf.Ticker(ticker)
    hist = stock.history(period=period)
    hist.reset_index(inplace=True)
    return hist

def plot_stock_price(hist, ticker):
    fig = px.line(hist, x="Date", y="Close", title=f"{ticker} Stock price (Last 6 months)", markers=True)
    st.plotly_chart(fig)


#------- AI Agents -------#

web_search_agent = Agent(
    name="Web Search Agent",
    role="Search the web for relevant information.",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[DuckDuckGo()],
    instructions=[
        "Answer clearly and directly.",
        "Use reliable sources.",
        "Include links or references to your sources.",
        "Keep the response concise unless more detail is requested."
    ],
    show_tool_calls=True,
    markdown=True,
)


financial_agent = Agent(
    name="Financial Agent",
    role="Provide financial information and stock analysis.",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[
        YFinanceTools(
            stock_price=True,
            analyst_recommendations=True,
            stock_fundamentals=True,
            company_news=True,
        )
    ],
    instructions=[
        "Use tables for financial data.",
        "Highlight the most important numbers.",
        "Summarize analyst recommendations.",
        "Include recent company news when relevant."
    ],
    show_tool_calls=True,
    markdown=True,
)


multi_ai_agent = Agent(
    team=[web_search_agent, financial_agent],
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions=[
        "Give one clear, well-organized answer.",
        "Use tables when they make the information easier to read.",
        "Include sources.",
        "Avoid repeating information."
    ],
    show_tool_calls=True,
    markdown=True,
)
#------- Web App -------#

st.set_page_config(page_title="Stock Price Analysis", layout="wide")
st.title("Stock Price Analysis")

st.header("Real-Time Day Trading Analytics with AI Agents")

ticker = st.text_input("Enter the stock ticker symbol:").upper()

if st.button("Analyze"):

    if ticker:
        with st.spinner("Fetching real-time data. Please wait..."):

            hist = extract_data(ticker)
            st.subheader("AI-Generated Analysis")
            ai_response = multi_ai_agent.run(
                f"Summarize the analyst recommendations and share the latest news for {ticker}."
            )
            clean_response = re.sub(
                r"(Running:[\s\S]*?\n\n)|(^transfer_task_to_finance_ai_agent.*\n?)",
                "",
                ai_response.content,
                flags=re.MULTILINE,
            ).strip()

            st.markdown(clean_response)

            # Display the charts
            st.subheader("Data Visualization")
            plot_stock_price(hist, ticker)

    else:
        st.error("Invalid ticker. Please enter a valid stock ticker symbol.")



