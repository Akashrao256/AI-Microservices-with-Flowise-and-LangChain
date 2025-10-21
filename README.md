# 🤖 AI Microservices with LangChain

A comprehensive AI microservices platform built with **LangChain** and **FastAPI**, featuring text summarization, document Q&A, and dynamic learning path generation. Currently running successfully with **Ollama** integration for local LLM inference.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-green.svg)
![LangChain](https://img.shields.io/badge/LangChain-0.1.4-orange.svg)
![Status](https://img.shields.io/badge/Status-Running-brightgreen.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Table of Contents

- [Features](#-features)
- [Architecture](#-architecture)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Running the Application](#-running-the-application)
- [API Documentation](#-api-documentation)
- [Frontend Interface](#-frontend-interface)
- [API Endpoints](#-api-endpoints)
- [Usage Examples](#-usage-examples)
- [Project Structure](#-project-structure)
- [Technologies Used](#-technologies-used)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Features

### 🔹 Currently Available
- **Health Check**: API status monitoring
- **API Documentation**: Interactive Swagger UI
- **Modular Architecture**: Clean service separation

### 🔹 Available Services (Temporarily Disabled)
- **Text Summarization**: Multiple summary types and focused summarization
- **Document Q&A**: Vector-based document retrieval with source attribution
- **Dynamic Learning Path Generation**: Personalized learning paths with progress tracking

*Note: Services are temporarily disabled for debugging but can be easily re-enabled by uncommenting imports and endpoints in `main.py`.*

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (HTML/JS)                       │
│              Modern UI with TailwindCSS                      │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI REST API                          │
│                  (main.py - Endpoints)                       │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Service Layer                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │Summarization │  │ Document Q&A │  │Learning Path │      │
│  │   Service    │  │   Service    │  │   Service    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    LLM Service Layer                         │
│         (OpenRouter / Ollama / Local Models)                 │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│              Vector Store (FAISS) + Embeddings               │
│           (HuggingFace Sentence Transformers)                │
└─────────────────────────────────────────────────────────────┘
```

## 📦 Prerequisites

- **Python 3.9+**
- **pip** (Python package manager)
- **Git**
- **Ollama** (optional, for local models) - [Install Ollama](https://ollama.ai/)
- **OpenRouter API Key** (optional, for cloud models) - [Get API Key](https://openrouter.ai/)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd "AI Microservices with Flowise + LangChain"
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download Sentence Transformer Model (First Run)

The application will automatically download the embedding model on first run. This may take a few minutes.

## ⚙️ Configuration

### 1. Create Environment File

Copy the example environment file:

```bash
copy .env.example .env
```

### 2. Configure Settings

Edit `.env` file:

```env
# For OpenRouter (Cloud LLMs)
OPENROUTER_API_KEY=your_api_key_here
DEFAULT_MODEL=openai/gpt-3.5-turbo
USE_LOCAL_MODEL=false

# For Ollama (Local LLMs)
USE_LOCAL_MODEL=true
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama2

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
```

### 3. LLM Provider Options

#### Option A: Use Ollama (Local, Free)

1. Install Ollama from [ollama.ai](https://ollama.ai/)
2. Pull a model:
   ```bash
   ollama pull llama2
   # or
   ollama pull mistral
   ```
3. Set `USE_LOCAL_MODEL=true` in `.env`

#### Option B: Use OpenRouter (Cloud, Paid)

1. Get API key from [openrouter.ai](https://openrouter.ai/)
2. Set `OPENROUTER_API_KEY` in `.env`
3. Set `USE_LOCAL_MODEL=false` in `.env`
4. Choose your model:
   - `openai/gpt-3.5-turbo` (Fast, affordable)
   - `anthropic/claude-2` (High quality)
   - `meta-llama/llama-2-70b-chat` (Open source)

## 🎯 Running the Application

### Quick Start

1. **Start Ollama**:
   ```bash
   ollama serve  # Keep running in background
   ollama pull llama2  # Pull required model
   ```

2. **Run the Application**:
   ```bash
   python main.py
   ```

3. **Access Points**:
   - **Health Check**: http://localhost:8000/
   - **API Documentation**: http://localhost:8000/api/docs
   - **Status**: Server runs on `http://localhost:8000`

### Current Status

✅ **Application is running successfully!**
- Server starts without errors
- Health check returns proper status
- API documentation accessible via Swagger UI
- All services temporarily disabled for debugging (can be re-enabled)

### Re-enabling Services

To enable full functionality:

1. **Uncomment service imports** in `main.py`:
   ```python
   from services import (
       summarization_service,
       document_qa_service,
       learning_path_service
   )
   ```

2. **Uncomment endpoints** in `main.py`

3. **Restart the server**:
   ```bash
   python main.py
   ```

*Note: Services may need Ollama running for full functionality.*

## 📚 API Documentation

### Interactive Documentation

Visit http://localhost:8000/api/docs for interactive API documentation with:
- All available endpoints
- Request/response schemas
- Try-it-out functionality
- Authentication details

### Postman Collection

Import `AI_Microservices_Postman_Collection.json` into Postman for ready-to-use API requests.

## 🎨 Frontend Interface

The application includes a modern, responsive web interface built with:
- **TailwindCSS** for styling
- **Font Awesome** for icons
- **Vanilla JavaScript** for interactivity

### Features:
- Tab-based navigation
- Real-time API interaction
- Loading states and notifications
- Responsive design for mobile/desktop

## 🔌 API Endpoints

### Health Check

```http
GET /
```

Returns service status and version information.

---

### Text Summarization

#### Summarize Text

```http
POST /api/summarize
Content-Type: application/json

{
  "text": "Your long text here...",
  "summary_type": "concise"  // concise, detailed, or bullet_points
}
```

#### Focused Summarization

```http
POST /api/summarize/focused
Content-Type: application/json

{
  "text": "Your text here...",
  "focus_area": "machine learning concepts"
}
```

#### Summarize File

```http
POST /api/summarize/file
Content-Type: multipart/form-data

file: [text file]
summary_type: concise
```

---

### Document Q&A

#### Add Document

```http
POST /api/documents/add
Content-Type: application/json

{
  "text": "Document content...",
  "collection_name": "my_docs",
  "metadata": {
    "source": "Book Chapter 1",
    "author": "John Doe"
  }
}
```

#### Upload Document File

```http
POST /api/documents/upload
Content-Type: multipart/form-data

file: [pdf/docx/txt file]
collection_name: my_docs
```

#### Query Documents

```http
POST /api/documents/query
Content-Type: application/json

{
  "question": "What is machine learning?",
  "collection_name": "my_docs",
  "k": 3
}
```

#### List Collections

```http
GET /api/documents/collections
```

#### Delete Collection

```http
DELETE /api/documents/collections/{collection_name}
```

---

### Learning Path

#### Generate Learning Path

```http
POST /api/learning-path/generate
Content-Type: application/json

{
  "topic": "Python Programming",
  "skill_level": "beginner",
  "duration_weeks": 8,
  "goals": [
    "Build web applications",
    "Master data structures"
  ]
}
```

#### Suggest Resources

```http
POST /api/learning-path/resources
Content-Type: application/json

{
  "topic": "Machine Learning",
  "resource_types": ["books", "courses", "videos"]
}
```

#### Assess Progress

```http
POST /api/learning-path/assess
Content-Type: application/json

{
  "topic": "Python Programming",
  "completed_items": [
    "Python basics",
    "Data structures"
  ],
  "current_week": 3,
  "total_weeks": 8
}
```

#### Generate Quiz

```http
POST /api/learning-path/quiz
Content-Type: application/json

{
  "topic": "Python Data Structures",
  "difficulty": "medium",
  "num_questions": 5
}
```

## 💡 Usage Examples

### Currently Available

#### Health Check
```bash
curl http://localhost:8000/
# Returns: {"status": "healthy", "version": "1.0.0", "services": {...}}
```

#### API Documentation
Visit http://localhost:8000/api/docs for interactive testing.

### Services (When Re-enabled)

#### Text Summarization
```bash
curl -X POST "http://localhost:8000/api/summarize" \
  -H "Content-Type: application/json" \
  -d '{"text": "Your long text here", "summary_type": "concise"}'
```

#### Document Q&A
```bash
# Add document
curl -X POST "http://localhost:8000/api/documents/add" \
  -H "Content-Type: application/json" \
  -d '{"text": "Document content", "collection_name": "my_docs"}'

# Query document
curl -X POST "http://localhost:8000/api/documents/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is this about?", "collection_name": "my_docs"}'
```

#### Learning Path Generation
```bash
curl -X POST "http://localhost:8000/api/learning-path/generate" \
  -H "Content-Type: application/json" \
  -d '{"topic": "Machine Learning", "skill_level": "beginner", "duration_weeks": 4}'
```

## 📁 Project Structure

```
AI Microservices with Flowise + LangChain/
├── main.py                          # FastAPI application entry point
├── config.py                        # Configuration and settings
├── requirements.txt                 # Python dependencies
├── .env.example                     # Environment variables template
├── .gitignore                       # Git ignore rules
├── README.md                        # This file
├── AI_Microservices_Postman_Collection.json  # Postman collection
│
├── models/                          # Pydantic models
│   ├── __init__.py
│   └── schemas.py                   # Request/response schemas
│
├── services/                        # Business logic services
│   ├── __init__.py
│   ├── llm_service.py              # LLM provider management
│   ├── summarization_service.py    # Text summarization
│   ├── document_qa_service.py      # Document Q&A
│   └── learning_path_service.py    # Learning path generation
│
├── frontend/                        # Web interface
│   ├── index.html                  # Main HTML page
│   └── script.js                   # Frontend JavaScript
│
└── data/                           # Data storage (auto-created)
    ├── vector_store/               # FAISS vector databases
    └── uploads/                    # Uploaded files
```

## 🛠️ Technologies Used

### Backend
- **FastAPI** - Modern Python web framework
- **LangChain** - LLM application framework
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### AI/ML
- **LangChain Community** - LLM integrations
- **FAISS** - Vector similarity search
- **Sentence Transformers** - Text embeddings
- **HuggingFace** - Pre-trained models

### Document Processing
- **PyPDF** - PDF parsing
- **python-docx** - DOCX parsing
- **Unstructured** - Document preprocessing

### Frontend
- **TailwindCSS** - Utility-first CSS
- **Font Awesome** - Icon library
- **Vanilla JavaScript** - No framework overhead

### LLM Providers
- **OpenRouter** - Access to multiple LLMs
- **Ollama** - Local LLM deployment
- **OpenAI Compatible APIs** - Flexible integration

## 🔧 Troubleshooting

### Current Status Notes

**✅ Application is running successfully!**
- Server starts without errors
- Health check and API documentation are fully functional
- Services are temporarily disabled for debugging purposes

**To re-enable services:**
1. Edit `main.py` and uncomment the service imports and endpoints
2. Restart the server: `python main.py`
3. Ensure Ollama is running for LLM-dependent features

### Common Issues

#### 1. Module Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

#### 2. Ollama Connection Error
```bash
# Check if Ollama is running
ollama list

# Start Ollama service
ollama serve
```

#### 3. Port Already in Use
Change the port in `config/settings.py`:
```env
API_PORT=8001
```

#### 4. Service Initialization Issues
- Services are currently disabled in `main.py`
- Uncomment imports and endpoints to re-enable
- Check terminal logs for specific errors

## 🚀 Deployment

### Docker Deployment (Optional)

Create `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "main.py"]
```

Build and run:

```bash
docker build -t ai-microservices .
docker run -p 8000:8000 --env-file .env ai-microservices
```

### Cloud Deployment

The application can be deployed to:
- **Heroku**
- **AWS EC2/ECS**
- **Google Cloud Run**
- **Azure App Service**
- **DigitalOcean App Platform**

## 📈 Performance Optimization

- **Caching**: Implement Redis for response caching
- **Async Processing**: Use Celery for long-running tasks
- **Load Balancing**: Deploy multiple instances behind nginx
- **Database**: Use PostgreSQL with pgvector for production

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

Created as part of the AI Microservices Assignment

## 🙏 Acknowledgments

- **LangChain** for the amazing LLM framework
- **FastAPI** for the excellent web framework
- **HuggingFace** for pre-trained models
- **OpenRouter** for LLM access
- **Ollama** for local LLM deployment

## 📞 Support

For issues and questions:
- Open an issue on GitHub
- Check the API documentation at `/api/docs`
- Review the Postman collection for examples

---

**Happy Coding! 🚀**
