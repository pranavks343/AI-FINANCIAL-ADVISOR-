# 🔑 API Key Setup Guide

This guide will help you set up the required API keys for the AI Financial Advisor application.

## Required: OpenAI API Key

The OpenAI API key is required for:
- 🤖 AI Chatbot feature
- 📚 Knowledge Base (RAG) feature

### Step 1: Get Your OpenAI API Key

1. Visit https://platform.openai.com/api-keys
2. Sign in to your OpenAI account (or create one)
3. Click **"Create new secret key"**
4. Give it a name (e.g., "AI Financial Advisor")
5. Copy the key (starts with `sk-...`)
6. ⚠️ **Important**: Save it securely - you won't be able to see it again!

### Step 2: Configure the API Key

#### Option A: Using .env file (Recommended)

Create a file named `.env` in the project root (`AI FINANCIAL ADVISOR/.env`):

```env
OPENAI_API_KEY=sk-your-actual-api-key-here
NEWS_API_KEY=your-news-api-key-here
```

#### Option B: Environment Variable

**Mac/Linux:**
```bash
export OPENAI_API_KEY="sk-your-actual-api-key-here"
```

**Windows:**
```cmd
set OPENAI_API_KEY=sk-your-actual-api-key-here
```

### Step 3: Restart the Application

After setting up your API key:
1. Stop the current application (Ctrl+C)
2. Restart using `./run_app.sh` or `streamlit run main.py`

## Optional: NewsAPI Key

The NewsAPI key enhances the Market News feature with more sources.

### Get NewsAPI Key

1. Visit https://newsapi.org/
2. Sign up for a free account
3. Get your API key from the dashboard
4. Add to `.env` file:

```env
NEWS_API_KEY=your-news-api-key-here
```

**Note**: The app works without NewsAPI, but with limited news sources.

## 🧪 Testing Your Setup

### Test OpenAI API Key

1. Open the application
2. Go to **AI Chatbot** page
3. If configured correctly, you'll see the chat interface
4. If not configured, you'll see setup instructions

### Test NewsAPI Key

1. Go to **Market News** page
2. Click "Fetch" button
3. If NewsAPI is configured, you'll see news from multiple sources
4. Without it, you'll still see Moneycontrol headlines

## 🔒 Security Best Practices

1. **Never share your API keys** - They're like passwords
2. **Never commit .env to Git** - It's already in `.gitignore`
3. **Rotate keys periodically** - Generate new keys from time to time
4. **Monitor usage** - Check OpenAI dashboard for API usage
5. **Set usage limits** - Configure spending limits on OpenAI dashboard

## 💰 API Costs

### OpenAI API
- **Free tier**: $5 credit for new accounts (3 months)
- **Pay-as-you-go**: Charges based on tokens used
- **GPT-4**: ~$0.03 per 1K tokens (input), ~$0.06 per 1K tokens (output)
- **GPT-3.5-turbo**: Much cheaper, ~$0.001 per 1K tokens

**Tip**: Start with GPT-3.5-turbo for testing, then upgrade to GPT-4 if needed.

### NewsAPI
- **Free tier**: 100 requests per day
- **Paid plans**: Starting at $449/month for more requests

## 🐛 Troubleshooting

### "Incorrect API key provided"
- Double-check your API key (no extra spaces)
- Ensure it starts with `sk-`
- Verify it's active on OpenAI platform

### "API key not configured"
- Make sure `.env` file is in the project root
- Restart the application after setting the key
- Check that `python-dotenv` is installed: `pip install python-dotenv`

### "Rate limit exceeded"
- You've exceeded OpenAI's rate limits
- Wait a few minutes and try again
- Check your OpenAI dashboard for current limits

## 📞 Support

If you continue to have issues:
1. Check the [OpenAI Status Page](https://status.openai.com/)
2. Review the [OpenAI API Documentation](https://platform.openai.com/docs)
3. Contact OpenAI Support for API-specific issues

---

**Ready to start?** Run `./run_app.sh` and enjoy your AI Financial Advisor! 🚀

