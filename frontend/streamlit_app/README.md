# AI Financial Advisor - Frontend Application

A comprehensive financial advisory Streamlit application with integrated AI capabilities, market data analysis, news aggregation, and document-based Q&A.

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Keys

Create a `.env` file in the project root (`AI FINANCIAL ADVISOR/.env`):

```env
# Required for AI Chatbot and Knowledge Base (RAG)
OPENAI_API_KEY=your_openai_api_key_here

# Optional - for enhanced news features
NEWS_API_KEY=your_news_api_key_here
```

**Get API Keys:**
- **OpenAI**: https://platform.openai.com/api-keys
- **NewsAPI** (optional): https://newsapi.org/

### 3. Run the Application

```bash
streamlit run main.py
```

Or on a custom port:

```bash
streamlit run main.py --server.port 8585
```

## ✨ Features

### 🏠 Home
Welcome page with feature overview

### 📊 Portfolio Analyzer
- Real-time stock data via Yahoo Finance
- Optional OpenBB integration for advanced metrics
- Historical price charts and analysis
- Support for Indian (TCS.NS, INFY.NS) and US stocks (AAPL, GOOGL)

### 📰 Market News
- Financial news from NewsAPI (Reuters, Yahoo Finance, etc.)
- Moneycontrol headlines for Indian markets
- Customizable search queries and article count

### 🤖 AI Chatbot
- GPT-powered financial advice
- Ask questions about investments, credit, planning
- Requires OpenAI API key

### 📈 Planning Tools
- **SIP Goal Planner**: Calculate monthly SIP needed for financial goals
- **Retirement Calculator**: Estimate retirement corpus based on current expenses

### 💳 Credit Score Tips
- Credit score improvement strategies
- Financial health assessment tools

### 📚 Knowledge Base (RAG)
- Upload financial documents (PDF, HTML, MD, TXT)
- Build searchable indexes
- Ask questions and get AI-powered answers from your documents
- Requires OpenAI API key

### 🏛 Government Data
- Extract tables from government PDFs (RBI, SEBI, MoF reports)
- Automated table parsing and display
- Requires Java for tabula-py

## 📁 Project Structure

```
frontend/streamlit_app/
├── main.py                  # Main Streamlit application
├── config.py               # Configuration and environment setup
├── requirements.txt        # Python dependencies
├── modules/                # Integrated backend modules
│   ├── market_data.py      # Yahoo Finance & OpenBB integration
│   ├── news_fetcher.py     # NewsAPI & Moneycontrol scraper
│   ├── gov_data_loader.py  # PDF table extraction
│   └── rag_qa.py           # LangChain RAG system
├── Home.py                 # Home page
├── Portfolio.py            # Portfolio analyzer
├── MarketNews.py           # Market news
├── Chatbot.py              # AI chatbot
├── PlanningTools.py        # Financial planning tools
├── CreditScoreTips.py      # Credit score tips
├── KnowledgeBase.py        # RAG-based Q&A
└── GovData.py             # Government data parser
```

## 🔧 Configuration

### Environment Variables

- `OPENAI_API_KEY`: Required for AI Chatbot and Knowledge Base features
- `NEWS_API_KEY`: Optional, enhances market news features

### Optional Features

Some features are optional and will gracefully degrade if dependencies are missing:

- **OpenBB**: Advanced stock metrics (install separately if needed)
- **tabula-py**: PDF table extraction (requires Java)
- **LangChain**: Knowledge Base RAG system

## 🐛 Troubleshooting

### "OpenAI API key not configured"
1. Get an API key from https://platform.openai.com/api-keys
2. Create a `.env` file in the project root with `OPENAI_API_KEY=your_key_here`
3. Restart the application

### "tabula-py not installed" or PDF extraction fails
1. Install Java: https://www.java.com/download/
2. Install tabula-py: `pip install tabula-py`

### "LangChain not installed"
Install LangChain dependencies:
```bash
pip install langchain langchain-openai langchain-community langchain-text-splitters faiss-cpu
```

### Import Errors
Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

## 📝 Notes

- The application works entirely as a standalone frontend
- No backend server required - all functionality is integrated
- API keys are loaded from `.env` file in the project root
- Vector stores for RAG are saved in `models/vector_store/`

## 📄 License

This project is for educational and personal use.

