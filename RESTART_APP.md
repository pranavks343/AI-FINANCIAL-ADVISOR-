# 🔄 How to Restart the App Properly

## The Issue
The app was running **without the virtual environment**, so it couldn't find the `pypdf` package needed for PDF loading in the Knowledge Base.

## ✅ Solution Applied

I've updated the `run_app.sh` script to:
1. ✅ Automatically activate the virtual environment
2. ✅ Check if venv exists (creates if needed)
3. ✅ Install all required packages
4. ✅ Run Streamlit with the correct Python environment

## 🚀 How to Restart the App

### Step 1: Stop the Current App
In your terminal where Streamlit is running, press:
```
Ctrl + C
```

### Step 2: Restart with the Updated Script

#### Option A: Using the Script (Recommended)
```bash
cd "/Users/pranavks/developed projects/AI FINANCIAL ADVISOR"
./run_app.sh
```

#### Option B: Manual (if script doesn't work)
```bash
cd "/Users/pranavks/developed projects/AI FINANCIAL ADVISOR"
source venv/bin/activate
cd frontend/streamlit_app
streamlit run main.py
```

### Step 3: Verify It's Working
1. The app will start at `http://localhost:8501`
2. Go to **📚 Knowledge Base (RAG)**
3. Upload a PDF file
4. Build the index
5. It should work now! ✅

## 📦 Packages Now Available

The virtual environment includes:
- ✅ `pypdf` - For reading PDF files
- ✅ `unstructured` - For reading HTML files
- ✅ All LangChain dependencies
- ✅ OpenAI, Streamlit, etc.

## 🧪 Quick Test

After restarting, you can test the PDF loading works:
```bash
cd "/Users/pranavks/developed projects/AI FINANCIAL ADVISOR"
source venv/bin/activate
python3 -c "from langchain_community.document_loaders import PyPDFLoader; print('✅ PyPDFLoader works!')"
```

---

**Remember**: Always run the app using `./run_app.sh` or activate the venv first!

