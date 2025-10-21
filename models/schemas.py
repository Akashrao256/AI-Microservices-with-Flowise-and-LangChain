from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


# Summarization Schemas
class SummarizationRequest(BaseModel):
    text: str = Field(..., description="Text to summarize")
    summary_type: str = Field(
        default="concise",
        description="Type of summary: concise, detailed, or bullet_points"
    )


class FocusedSummarizationRequest(BaseModel):
    text: str = Field(..., description="Text to summarize")
    focus_area: str = Field(..., description="Specific area to focus on")


class SummarizationResponse(BaseModel):
    summary: str
    original_length: int
    summary_length: int
    compression_ratio: Optional[float] = None
    summary_type: Optional[str] = None
    focus_area: Optional[str] = None


# Document QA Schemas
class AddDocumentRequest(BaseModel):
    text: str = Field(..., description="Document text")
    collection_name: str = Field(
        default="default",
        description="Collection name to store the document"
    )
    metadata: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Optional metadata for the document"
    )


class QueryDocumentRequest(BaseModel):
    question: str = Field(..., description="Question to ask")
    collection_name: str = Field(
        default="default",
        description="Collection to query"
    )
    k: int = Field(
        default=3,
        description="Number of relevant documents to retrieve"
    )


class DocumentSource(BaseModel):
    content: str
    metadata: Dict[str, Any]


class QueryDocumentResponse(BaseModel):
    question: str
    answer: str
    sources: List[DocumentSource]
    collection: str


# Learning Path Schemas
class LearningPathRequest(BaseModel):
    topic: str = Field(..., description="Topic or skill to learn")
    skill_level: str = Field(
        default="beginner",
        description="Current skill level: beginner, intermediate, or advanced"
    )
    duration_weeks: int = Field(
        default=4,
        description="Duration of the learning path in weeks"
    )
    goals: Optional[List[str]] = Field(
        default=None,
        description="Specific learning goals"
    )


class ResourceRequest(BaseModel):
    topic: str = Field(..., description="Topic to find resources for")
    resource_types: Optional[List[str]] = Field(
        default=None,
        description="Types of resources: books, courses, videos, articles, practice"
    )


class ProgressAssessmentRequest(BaseModel):
    topic: str = Field(..., description="Learning topic")
    completed_items: List[str] = Field(..., description="List of completed items")
    current_week: int = Field(..., description="Current week number")
    total_weeks: int = Field(..., description="Total weeks in the plan")


class QuizRequest(BaseModel):
    topic: str = Field(..., description="Topic to quiz on")
    difficulty: str = Field(
        default="medium",
        description="Difficulty level: easy, medium, or hard"
    )
    num_questions: int = Field(
        default=5,
        description="Number of questions to generate"
    )


# Generic Response
class StatusResponse(BaseModel):
    status: str
    message: str
    data: Optional[Dict[str, Any]] = None


class HealthResponse(BaseModel):
    status: str
    version: str
    services: Dict[str, str]
