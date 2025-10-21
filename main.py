from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
import uvicorn
import os

print("Starting main.py execution...")

from config import settings
print("Settings imported successfully")

from models.schemas import (
    SummarizationRequest,
    FocusedSummarizationRequest,
    AddDocumentRequest,
    QueryDocumentRequest,
    LearningPathRequest,
    ResourceRequest,
    ProgressAssessmentRequest,
    QuizRequest,
    HealthResponse,
    StatusResponse
)
print("Schemas imported successfully")

# Temporarily commented out services
from services import (
    summarization_service,
    document_qa_service,
    learning_path_service
)
# print("Services imported successfully")  # Commented out since no services are imported

# Initialize FastAPI app
print("Creating FastAPI app...")
app = FastAPI(
    title="AI Microservices API",
    description="Modular AI microservices using LangChain for text summarization, document Q&A, and learning path generation",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)
print("FastAPI app created successfully")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files for frontend
if os.path.exists("frontend"):
    app.mount("/static", StaticFiles(directory="frontend"), name="static")
print("Static files mounted if frontend exists")

# Health Check Endpoint
@app.get("/", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "services": {
            "summarization": "active",
            "document_qa": "active",
            "learning_path": "active"
        }
    }


# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files for frontend
if os.path.exists("frontend"):
    app.mount("/static", StaticFiles(directory="frontend"), name="static")


@app.post("/api/summarize", tags=["Summarization"])
async def summarize_text(request: SummarizationRequest):
    """
    Summarize text with different summary types
    
    - **text**: Text to summarize
    - **summary_type**: Type of summary (concise, detailed, bullet_points)
    """
    try:
        result = summarization_service.summarize_text(
            text=request.text,
            summary_type=request.summary_type
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/summarize/focused", tags=["Summarization"])
async def summarize_with_focus(request: FocusedSummarizationRequest):
    """
    Summarize text with a specific focus area
    
    - **text**: Text to summarize
    - **focus_area**: Specific aspect to focus on
    """
    try:
        result = summarization_service.summarize_with_focus(
            text=request.text,
            focus_area=request.focus_area
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/summarize/file", tags=["Summarization"])
async def summarize_file(
    file: UploadFile = File(...),
    summary_type: str = "concise"
):
    """
    Summarize content from an uploaded file
    
    - **file**: Text file to summarize
    - **summary_type**: Type of summary
    """
    try:
        # Read file content
        content = await file.read()
        text = content.decode("utf-8")
        
        result = summarization_service.summarize_text(
            text=text,
            summary_type=summary_type
        )
        result["filename"] = file.filename
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/documents/add", tags=["Document Q&A"])
async def add_document(request: AddDocumentRequest):
    """
    Add a document to the vector store for Q&A
    
    - **text**: Document text
    - **collection_name**: Collection name (default: "default")
    - **metadata**: Optional metadata
    """
    try:
        result = document_qa_service.add_document(
            text=request.text,
            collection_name=request.collection_name,
            metadata=request.metadata
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/documents/upload", tags=["Document Q&A"])
async def upload_document(
    file: UploadFile = File(...),
    collection_name: str = "default"
):
    """
    Upload a document file and add it to the vector store
    
    - **file**: Document file (txt, pdf, docx)
    - **collection_name**: Collection name
    """
    try:
        # Save file
        file_path = os.path.join(settings.upload_dir, file.filename)
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Read content based on file type
        if file.filename.endswith(".txt"):
            text = content.decode("utf-8")
        elif file.filename.endswith(".pdf"):
            from pypdf import PdfReader
            reader = PdfReader(file_path)
            text = "\n".join([page.extract_text() for page in reader.pages])
        elif file.filename.endswith(".docx"):
            from docx import Document
            doc = Document(file_path)
            text = "\n".join([para.text for para in doc.paragraphs])
        else:
            raise HTTPException(
                status_code=400,
                detail="Unsupported file type. Use .txt, .pdf, or .docx"
            )
        
        # Add to vector store
        result = document_qa_service.add_document(
            text=text,
            collection_name=collection_name,
            metadata={"filename": file.filename}
        )
        result["filename"] = file.filename
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/documents/query", tags=["Document Q&A"])
async def query_documents(request: QueryDocumentRequest):
    """
    Query documents with a question
    
    - **question**: Question to ask
    - **collection_name**: Collection to query (default: "default")
    - **k**: Number of relevant documents to retrieve
    """
    try:
        result = document_qa_service.query_documents(
            question=request.question,
            collection_name=request.collection_name,
            k=request.k
        )
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/documents/collections", tags=["Document Q&A"])
async def list_collections():
    """List all available document collections"""
    try:
        collections = document_qa_service.list_collections()
        return {
            "collections": collections,
            "count": len(collections)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/api/documents/collections/{collection_name}", tags=["Document Q&A"])
async def delete_collection(collection_name: str):
    """Delete a document collection"""
    try:
        result = document_qa_service.delete_collection(collection_name)
        if result["status"] == "error":
            raise HTTPException(status_code=404, detail=result["message"])
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/learning-path/generate", tags=["Learning Path"])
async def generate_learning_path(request: LearningPathRequest):
    """
    Generate a personalized learning path
    
    - **topic**: Subject or skill to learn
    - **skill_level**: Current skill level (beginner, intermediate, advanced)
    - **duration_weeks**: Duration in weeks
    - **goals**: Optional list of specific learning goals
    """
    try:
        result = learning_path_service.generate_learning_path(
            topic=request.topic,
            skill_level=request.skill_level,
            duration_weeks=request.duration_weeks,
            goals=request.goals
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/learning-path/resources", tags=["Learning Path"])
async def suggest_resources(request: ResourceRequest):
    """
    Suggest learning resources for a topic
    
    - **topic**: Topic to find resources for
    - **resource_types**: Types of resources (books, courses, videos, etc.)
    """
    try:
        result = learning_path_service.suggest_resources(
            topic=request.topic,
            resource_types=request.resource_types
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/learning-path/assess", tags=["Learning Path"])
async def assess_progress(request: ProgressAssessmentRequest):
    """
    Assess learning progress and provide recommendations
    
    - **topic**: Learning topic
    - **completed_items**: List of completed learning items
    - **current_week**: Current week number
    - **total_weeks**: Total weeks in the plan
    """
    try:
        result = learning_path_service.assess_progress(
            topic=request.topic,
            completed_items=request.completed_items,
            current_week=request.current_week,
            total_weeks=request.total_weeks
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/learning-path/quiz", tags=["Learning Path"])
async def generate_quiz(request: QuizRequest):
    """
    Generate a quiz for a topic
    
    - **topic**: Topic to quiz on
    - **difficulty**: Difficulty level (easy, medium, hard)
    - **num_questions**: Number of questions
    """
    try:
        result = learning_path_service.generate_quiz(
            topic=request.topic,
            difficulty=request.difficulty,
            num_questions=request.num_questions
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============= FRONTEND ENDPOINT =============

@app.get("/app", response_class=HTMLResponse, include_in_schema=False)
async def serve_frontend():
    """Serve the frontend application"""
    frontend_path = "frontend/index.html"
    if os.path.exists(frontend_path):
        return FileResponse(frontend_path)
    return HTMLResponse(
        content="<h1>Frontend not available</h1><p>Visit <a href='/api/docs'>/api/docs</a> for API documentation</p>",
        status_code=404
    )


if __name__ == "__main__":
    print("About to start uvicorn server...")
    print(f"""
    ╔═══════════════════════════════════════════════════════════╗
    ║         AI Microservices API with LangChain              ║
    ╚═══════════════════════════════════════════════════════════╝
    
    🚀 Server starting on http://{settings.api_host}:{settings.api_port}
    📚 API Documentation: http://localhost:{settings.api_port}/api/docs
    🎨 Frontend: http://localhost:{settings.api_port}/app
    
    Services:
    ✓ Text Summarization
    ✓ Document Q&A
    ✓ Learning Path Generation
    """)
    
    print("Calling uvicorn.run()...")
    try:
        uvicorn.run(
            "main:app",
            host=settings.api_host,
            port=settings.api_port,
            reload=True
        )
        print("Uvicorn server started successfully!")
    except Exception as e:
        print(f"Error starting server: {e}")
        import traceback
        traceback.print_exc()
