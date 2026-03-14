"""
API route handlers.
"""
from fastapi import APIRouter, HTTPException
from app.core.logger import setup_logger
from app.core.config import settings
from app.schemas.request import AskRequest, IngestRequest, CalculateRequest
from app.schemas.response import (
    AskResponse,
    HealthResponse,
    IngestResponse,
    CalculateResponse,
    SystemStatusResponse,
    Source
)
from app.agents.graph import agent_workflow
from app.rag.ingest import ingestion_pipeline
from app.rag.retriever import vector_retriever
from app.tools.calculator import calculator
from app.tools.system_status import system_status

logger = setup_logger(__name__)
router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint.
    Returns application status and metadata.
    """
    logger.info("Health check requested")
    
    return HealthResponse(
        status="healthy",
        app_name=settings.APP_NAME,
        environment=settings.APP_ENV,
        vector_store_initialized=vector_retriever.is_initialized()
    )


@router.post("/ask", response_model=AskResponse)
async def ask_question(request: AskRequest):
    """
    Main question-answering endpoint.
    Uses agent workflow to process queries with RAG and tools.
    """
    try:
        logger.info(f"Received query: {request.query}")
        
        # Run agent workflow
        result = agent_workflow.run(
            query=request.query,
            include_sources=request.include_sources
        )
        
        # Format sources
        sources = None
        if request.include_sources and result.get("retrieved_context"):
            sources = [
                Source(
                    document=ctx["metadata"].get("source", "Unknown"),
                    content=ctx["content"][:200] + "..." if len(ctx["content"]) > 200 else ctx["content"],
                    score=ctx.get("score")
                )
                for ctx in result["retrieved_context"]
            ]
        
        # Format tool result
        tool_used = result.get("tool_name")
        tool_result_text = None
        if result.get("tool_result"):
            tool_res = result["tool_result"]
            if isinstance(tool_res, dict):
                tool_result_text = tool_res.get("formatted", str(tool_res))
            else:
                tool_result_text = str(tool_res)
        
        response = AskResponse(
            answer=result.get("answer", "I couldn't generate an answer."),
            intent=result.get("intent", "UNKNOWN"),
            sources=sources,
            tool_used=tool_used,
            tool_result=tool_result_text
        )
        
        logger.info("Query processed successfully")
        return response
        
    except Exception as e:
        logger.error(f"Error processing query: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")


@router.post("/ingest", response_model=IngestResponse)
async def ingest_documents(request: IngestRequest):
    """
    Ingest documents into the vector store.
    Can ingest all documents or a specific file.
    """
    try:
        logger.info("Document ingestion requested")
        
        result = ingestion_pipeline.ingest(
            file_path=request.file_path,
            force_reindex=request.force_reindex
        )
        
        return IngestResponse(
            status=result["status"],
            documents_processed=result["documents_processed"],
            chunks_created=result["chunks_created"],
            message=result["message"]
        )
        
    except Exception as e:
        logger.error(f"Error during ingestion: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {str(e)}")


@router.post("/tool/calculate", response_model=CalculateResponse)
async def calculate_expression(request: CalculateRequest):
    """
    Direct calculator tool endpoint.
    Evaluates mathematical expressions.
    """
    try:
        logger.info(f"Calculation requested: {request.expression}")
        
        if not settings.ENABLE_TOOL_CALCULATOR:
            raise HTTPException(status_code=403, detail="Calculator tool is disabled")
        
        result = calculator.calculate(request.expression)
        
        return CalculateResponse(
            expression=request.expression,
            result=result.get("result", "Error"),
            success=result.get("success", False)
        )
        
    except Exception as e:
        logger.error(f"Calculation error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Calculation failed: {str(e)}")


@router.get("/tool/system-status", response_model=SystemStatusResponse)
async def get_system_status():
    """
    Direct system status tool endpoint.
    Returns system health metrics.
    """
    try:
        logger.info("System status requested")
        
        if not settings.ENABLE_TOOL_SYSTEM_STATUS:
            raise HTTPException(status_code=403, detail="System status tool is disabled")
        
        result = system_status.get_status()
        
        return SystemStatusResponse(
            status=result.get("status", "unknown"),
            components=result.get("components", {})
        )
        
    except Exception as e:
        logger.error(f"System status error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"System status check failed: {str(e)}")
