# AI Financial Advisor - Unified Application

A comprehensive financial advisory application that combines a Streamlit frontend with a FastAPI backend in a single, organized structure.

## 🏗️ Project Structure

```
unified_app/
├── app.py                 # FastAPI backend application
├── main.py               # Streamlit frontend application
├── run.py                # Application runner script
├── config.py             # Configuration and environment variables
├── requirements.txt      # Python dependencies
├── pages/                # Streamlit page modules
│   ├── home.py
│   ├── chatbot.py
│   ├── portfolio.py
│   ├── market_news.py
│   ├── planning_tools.py
│   ├── credit_score.py
│   ├── knowledge_base.py
│   └── gov_data.py
├── data/                 # Data processing modules
│   ├── market_data.py
│   ├── news_fetcher.py
│   └── gov_data_loader.py
├── llm/                  # LLM and AI modules
│   ├── rag_qa.py
│   └── financial_advisor_prompt.py
├── planner/              # Financial planning tools
│   ├── expense_tracker.py
│   ├── retirement_calculator.py
│   └── sip_goal_planner.py
├── models/               # Model storage
│   └── vector_store/     # FAISS vector stores
└── assets/               # Static assets
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Environment Variables

#### Option A: Easy Setup (Recommended)
Run the setup script to configure your API key:
```bash
python3 setup_api_key.py
```

#### Option B: Manual Setup
Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_openai_api_key_here
NEWS_API_KEY=your_news_api_key_here
ADVISOR_API_BASE=http://localhost:8000
```

#### Option C: Environment Variables
Set the environment variable directly:
```bash
# Mac/Linux
export OPENAI_API_KEY="your_actual_api_key_here"

# Windows
set OPENAI_API_KEY=your_actual_api_key_here
```

### 3. Run the Application

#### Option A: Run Both Frontend and Backend
```bash
python run.py both
```

#### Option B: Run Separately
```bash
# Terminal 1 - Backend
python run.py backend

# Terminal 2 - Frontend  
python run.py frontend
```

#### Option C: Run Individual Components
```bash
# Backend only
python app.py

# Frontend only
streamlit run main.py
```

## 🌐 Access Points

- **Frontend (Streamlit)**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## ✨ Features

### Frontend (Streamlit)
- 🏠 **Home**: Welcome page with feature overview
- 🤖 **AI Chatbot**: GPT-powered financial advice
- 📊 **Portfolio**: Stock tracking and analysis
- 📰 **Market News**: Real-time financial news
- 📈 **Planning Tools**: SIP, retirement, and goal planning
- 💳 **Credit Score**: Credit improvement tips
- 📚 **Knowledge Base**: RAG-powered document Q&A
- 🏛 **Gov Data**: Government document analysis

### Backend (FastAPI)
- **Stock Data**: Real-time market data via Yahoo Finance
- **News API**: Financial news aggregation
- **RAG System**: Document indexing and querying
- **Government Data**: PDF table extraction
- **CORS Enabled**: Cross-origin requests supported

## 🔧 Configuration

The application uses environment variables for configuration:

- `OPENAI_API_KEY`: Required for AI chatbot and RAG functionality
- `NEWS_API_KEY`: Optional, for enhanced news features
- `ADVISOR_API_BASE`: Backend API URL (default: http://localhost:8000)

## 📝 Development

### Adding New Pages
1. Create a new file in `pages/`
2. Implement a function with the naming pattern `show_page_name()`
3. Add the page to the navigation in `main.py`

### Adding New API Endpoints
1. Add routes to `app.py`
2. Create corresponding data processing functions in `data/` or `llm/`
3. Update frontend pages to use the new endpoints

## 🐛 Troubleshooting

### Common Issues

1. **"OpenAI API key not configured" or "Incorrect API key provided"**
   - Run `python3 setup_api_key.py` to configure your API key
   - Or set the environment variable: `export OPENAI_API_KEY="your_key_here"`
   - Test your API key: `python3 setup_api_key.py test`
   - Restart the application after setting the key

2. **"Connection refused" errors**
   - Ensure the backend is running on port 8000
   - Check if the API_BASE URL is correct
   - Run `python3 run.py both` to start both frontend and backend

3. **Import errors**
   - Make sure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python path and module structure
   - Try: `pip install --upgrade -r requirements.txt`

4. **Streamlit not found**
   - Install Streamlit: `pip install streamlit`
   - Or use: `python3 -m streamlit run main.py`

5. **Port already in use**
   - Stop other applications using ports 8000 or 8501
   - Or modify the ports in the configuration files

## 📄 License

This project is for educational and personal use.
