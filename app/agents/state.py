"""
Agent state definition for LangGraph.
Defines the structure of data passed between nodes.
"""
from typing import TypedDict, List, Optional, Dict, Any


class AgentState(TypedDict):
    """
    State structure for the agent workflow.
    Passed between nodes in the LangGraph.
    """
    # Input
    query: str
    
    # Classification
    intent: Optional[str]
    
    # RAG
    retrieved_context: Optional[List[Dict[str, Any]]]
    context_text: Optional[str]
    
    # Tools
    tool_name: Optional[str]
    tool_result: Optional[Dict[str, Any]]
    
    # Output
    answer: str
    
    # Metadata
    include_sources: bool
    error: Optional[str]
