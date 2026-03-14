"""
Pydantic schemas for API requests.
"""
from pydantic import BaseModel, Field
from typing import Optional


class AskRequest(BaseModel):
    """Request model for /ask endpoint."""
    query: str = Field(..., min_length=1, description="User question or request")
    include_sources: bool = Field(default=True, description="Whether to include source documents in response")
    
    class Config:
        json_schema_extra = {
            "example": {
                "query": "What is our leave policy for sick days?",
                "include_sources": True
            }
        }


class IngestRequest(BaseModel):
    """Request model for /ingest endpoint."""
    file_path: Optional[str] = Field(default=None, description="Specific file to ingest (optional)")
    force_reindex: bool = Field(default=False, description="Force reindexing even if index exists")
    
    class Config:
        json_schema_extra = {
            "example": {
                "file_path": None,
                "force_reindex": False
            }
        }


class CalculateRequest(BaseModel):
    """Request model for calculator tool."""
    expression: str = Field(..., description="Mathematical expression to evaluate")
    
    class Config:
        json_schema_extra = {
            "example": {
                "expression": "18% of 4500"
            }
        }
