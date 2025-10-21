# 🚀 Quick Setup Guide

This guide will help you get the AI Microservices platform up and running in minutes.

## 📋 Prerequisites Checklist

Before starting, make sure you have:

- [ ] Python 3.9 or higher installed
- [ ] pip (Python package manager)
- [ ] Git (optional, for cloning)
- [ ] At least 2GB of free disk space
- [ ] Internet connection (for downloading models)

## 🎯 Quick Start (5 Minutes)

### Step 1: Install Python Dependencies

Open terminal/command prompt in the project directory:

```bash
# Windows
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Step 2: Choose Your LLM Provider

You have two options:

#### Option A: Ollama (Local, Free, Recommended for Testing)

1. **Install Ollama**
   - Download from: https://ollama.ai/
   - Install the application

2. **Download a Model**
   ```bash
   ollama pull llama2
   ```

3. **Configure Environment**
   ```bash
   # Copy example config
   copy .env.example .env  # Windows
   cp .env.example .env    # Linux/Mac
   ```
   
   Edit `.env`:
   ```env
   USE_LOCAL_MODEL=true
   OLLAMA_MODEL=llama2
   ```

#### Option B: OpenRouter (Cloud, Paid, Better Quality)

1. **Get API Key**
   - Visit: https://openrouter.ai/
   - Sign up and get your API key

2. **Configure Environment**
   ```bash
   # Copy example config
   copy .env.example .env  # Windows
   cp .env.example .env    # Linux/Mac
   ```
   
   Edit `.env`:
   ```env
   OPENROUTER_API_KEY=your_api_key_here
   USE_LOCAL_MODEL=false
   DEFAULT_MODEL=openai/gpt-3.5-turbo
   ```

### Step 3: Run the Application

```bash
# Simple method
python main.py

# Or use the run script
# Windows
run.bat

# Linux/Mac
chmod +x run.sh
./run.sh
```

### Step 4: Access the Application

Open your browser and visit:

- **Frontend**: http://localhost:8000/app
- **API Docs**: http://localhost:8000/api/docs

## 🧪 Test the Installation

Run the test script to verify everything works:

```bash
# In a new terminal (keep the server running)
python test_api.py
```

## 🎨 Using the Frontend

1. **Open**: http://localhost:8000/app
2. **Try Text Summarization**:
   - Paste some text
   - Click "Summarize"
3. **Try Document Q&A**:
   - Add a document
   - Ask questions about it
4. **Try Learning Path**:
   - Enter a topic (e.g., "Python")
   - Generate a learning path

## 📡 Using the API

### With Postman

1. Import `AI_Microservices_Postman_Collection.json`
2. Set `base_url` variable to `http://localhost:8000`
3. Try the example requests

### With cURL

```bash
# Summarize text
curl -X POST "http://localhost:8000/api/summarize" \
  -H "Content-Type: application/json" \
  -d '{"text": "Your text here", "summary_type": "concise"}'
```

### With Python

```python
import requests

response = requests.post(
    "http://localhost:8000/api/summarize",
    json={"text": "Your text here", "summary_type": "concise"}
)
print(response.json())
```

## 🔧 Troubleshooting

### Issue: "Module not found" error

**Solution**:
```bash
pip install -r requirements.txt --upgrade
```

### Issue: "Connection refused" with Ollama

**Solution**:
```bash
# Check if Ollama is running
ollama list

# If not, start it
ollama serve
```

### Issue: Port 8000 already in use

**Solution**: Edit `.env` and change:
```env
API_PORT=8001
```

### Issue: Slow first request

**Explanation**: The first request downloads the embedding model (~90MB). This is normal and only happens once.

### Issue: Out of memory

**Solution**: 
- Use a smaller Ollama model: `ollama pull tinyllama`
- Or use OpenRouter instead of local models

## 📊 System Requirements

### Minimum
- **CPU**: 2 cores
- **RAM**: 4GB
- **Disk**: 2GB free space
- **OS**: Windows 10+, Ubuntu 20.04+, macOS 10.15+

### Recommended (for local models)
- **CPU**: 4+ cores
- **RAM**: 8GB+
- **Disk**: 10GB free space
- **GPU**: Optional, but improves performance

## 🎓 Next Steps

1. **Read the README**: Full documentation in `README.md`
2. **Explore API Docs**: http://localhost:8000/api/docs
3. **Try Examples**: Use the Postman collection
4. **Customize**: Modify services for your use case

## 💡 Tips

- **Start Simple**: Use Ollama with `tinyllama` for quick testing
- **Upgrade Later**: Switch to OpenRouter for better quality
- **Save Costs**: Use local models for development, cloud for production
- **Monitor Usage**: Check Ollama/OpenRouter usage to avoid surprises

## 📞 Getting Help

If you encounter issues:

1. Check the troubleshooting section above
2. Review the full README.md
3. Check server logs for error messages
4. Ensure all prerequisites are installed

## ✅ Verification Checklist

After setup, verify:

- [ ] Server starts without errors
- [ ] Frontend loads at http://localhost:8000/app
- [ ] API docs accessible at http://localhost:8000/api/docs
- [ ] Can summarize text
- [ ] Can add and query documents
- [ ] Can generate learning paths
- [ ] Test script passes all tests

---

**You're all set! Start building with AI Microservices! 🚀**
