"""
Pydantic schemas for API responses.
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime


class Source(BaseModel):
    """Source document information."""
    document: str = Field(..., description="Document name/path")
    content: str = Field(..., description="Relevant content snippet")
    score: Optional[float] = Field(default=None, description="Relevance score")


class AskResponse(BaseModel):
    """Response model for /ask endpoint."""
    answer: str = Field(..., description="Generated answer")
    intent: str = Field(..., description="Classified intent")
    sources: Optional[List[Source]] = Field(default=None, description="Source documents used")
    tool_used: Optional[str] = Field(default=None, description="Tool called, if any")
    tool_result: Optional[str] = Field(default=None, description="Tool output")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Response timestamp")
    
    class Config:
        json_schema_extra = {
            "example": {
                "answer": "According to the leave policy, employees are entitled to 10 sick days per year.",
                "intent": "KNOWLEDGE_RETRIEVAL",
                "sources": [
                    {
                        "document": "leave_policy.txt",
                        "content": "Employees receive 10 sick days annually...",
                        "score": 0.92
                    }
                ],
                "tool_used": None,
                "tool_result": None,
                "timestamp": "2026-03-13T10:30:00Z"
            }
        }


class HealthResponse(BaseModel):
    """Response model for /health endpoint."""
    status: str = Field(..., description="Service status")
    app_name: str = Field(..., description="Application name")
    environment: str = Field(..., description="Environment (dev/prod)")
    vector_store_initialized: bool = Field(..., description="Whether vector store is ready")
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class IngestResponse(BaseModel):
    """Response model for /ingest endpoint."""
    status: str = Field(..., description="Ingestion status")
    documents_processed: int = Field(..., description="Number of documents processed")
    chunks_created: int = Field(..., description="Number of chunks created")
    message: str = Field(..., description="Status message")


class CalculateResponse(BaseModel):
    """Response model for calculator tool."""
    expression: str = Field(..., description="Original expression")
    result: str = Field(..., description="Calculation result")
    success: bool = Field(..., description="Whether calculation succeeded")


class SystemStatusResponse(BaseModel):
    """Response model for system status tool."""
    status: str = Field(..., description="Overall system status")
    components: Dict[str, Any] = Field(..., description="Component-level status")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
