# 🤖 AI Financial Advisor

A comprehensive financial advisory application built with Streamlit, featuring AI-powered chatbot, real-time market data, news aggregation, and document-based Q&A using RAG (Retrieval Augmented Generation).

## ✨ Features

- **🤖 AI Chatbot** - GPT-powered financial advice and consultation
- **📊 Portfolio Analyzer** - Real-time stock data and analysis (Yahoo Finance + OpenBB)
- **📰 Market News** - Latest financial news from multiple sources
- **📈 Planning Tools** - SIP calculator and retirement planner
- **💳 Credit Score Tips** - Credit improvement strategies
- **📚 Knowledge Base (RAG)** - Upload and query financial documents
- **🏛 Government Data** - Extract tables from RBI, SEBI, and MoF reports

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Keys

Create a `.env` file in the project root:

```env
# Required for AI Chatbot and Knowledge Base
OPENAI_API_KEY=your_openai_api_key_here

# Optional - for enhanced news features
NEWS_API_KEY=your_news_api_key_here
```

**Get API Keys:**
- **OpenAI**: https://platform.openai.com/api-keys
- **NewsAPI** (optional): https://newsapi.org/

### 3. Run the Application

#### Option A: Using the startup script (Mac/Linux)
```bash
chmod +x run_app.sh
./run_app.sh
```

#### Option B: Direct command
```bash
cd frontend/streamlit_app
streamlit run main.py
```

#### Option C: Custom port
```bash
cd frontend/streamlit_app
streamlit run main.py --server.port 8585
```

The application will be available at **http://localhost:8501** (or your custom port)

## 📁 Project Structure

```
AI FINANCIAL ADVISOR/
├── frontend/
│   └── streamlit_app/          # Main application
│       ├── main.py              # Entry point
│       ├── config.py            # Configuration
│       ├── modules/             # Integrated modules
│       │   ├── market_data.py   # Stock data
│       │   ├── news_fetcher.py  # News aggregation
│       │   ├── gov_data_loader.py # PDF extraction
│       │   └── rag_qa.py        # RAG system
│       ├── *.py                 # Page modules
│       └── requirements.txt     # Dependencies
├── models/
│   └── vector_store/            # RAG vector databases
├── data/
│   └── investment_guides/       # Sample documents
├── requirements.txt             # Main dependencies
├── run_app.sh                   # Startup script
└── README.md                    # This file
```

## 🔧 Configuration

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes* | For AI Chatbot and Knowledge Base |
| `NEWS_API_KEY` | No | For enhanced news features |

*Required only for AI Chatbot and Knowledge Base features

### Optional Dependencies

Some features are optional and will gracefully degrade if dependencies are missing:

- **OpenBB** - Advanced stock metrics
- **tabula-py** - PDF table extraction (requires Java)
- **LangChain** - Knowledge Base RAG system

## 📊 Available Tools

### Portfolio Analyzer
- Real-time stock quotes
- Historical price charts
- Support for Indian (TCS.NS, INFY.NS) and US stocks (AAPL, GOOGL)
- P/E ratio, market cap, dividend yield

### Market News
- NewsAPI integration (Reuters, Yahoo Finance, etc.)
- Moneycontrol scraper for Indian markets
- Customizable search queries

### AI Chatbot
- Ask any financial question
- Get investment advice
- Credit and planning guidance
- Powered by GPT-4

### Planning Tools
- **SIP Goal Planner** - Calculate monthly investment needed
- **Retirement Calculator** - Estimate retirement corpus

### Knowledge Base (RAG)
- Upload financial documents (PDF, HTML, Markdown, Text)
- Build searchable vector indexes
- Ask questions and get AI-powered answers from your documents

### Government Data Parser
- Extract tables from government PDFs
- Support for RBI bulletins, SEBI reports, Budget documents
- Automated table parsing and display

## 🐛 Troubleshooting

### "OpenAI API key not configured"
1. Get an API key from https://platform.openai.com/api-keys
2. Create a `.env` file in the project root with `OPENAI_API_KEY=your_key_here`
3. Restart the application

### "tabula-py not installed" or PDF extraction fails
1. Install Java: https://www.java.com/download/
2. Install tabula-py: `pip install tabula-py`

### Import Errors
Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Port Already in Use
If port 8501 is occupied, use a custom port:
```bash
streamlit run main.py --server.port 8585
```

## 🔒 Security Notes

- Never commit your `.env` file with API keys
- The `.env` file is gitignored by default
- API keys are loaded securely from environment variables

## 📝 Development

The application is built as a standalone frontend with integrated modules:
- No backend server required
- All functionality integrated into frontend modules
- Direct API integrations (Yahoo Finance, OpenAI, NewsAPI)

## 📄 License

This project is for educational and personal use.

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

---

**Made with ❤️ using Streamlit, OpenAI, and Python**

