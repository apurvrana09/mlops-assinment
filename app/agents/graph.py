"""
LangGraph workflow definition.
Orchestrates the agent workflow using state graph.
"""
from langgraph.graph import StateGraph, END
from app.core.logger import setup_logger
from app.agents.state import AgentState
from app.agents.nodes import agent_nodes

logger = setup_logger(__name__)


class AgentWorkflow:
    """LangGraph-based agent workflow."""
    
    def __init__(self):
        """Initialize and compile the workflow graph."""
        logger.info("Initializing AgentWorkflow")
        self.graph = self._build_graph()
        logger.info("AgentWorkflow initialized")
    
    def _build_graph(self) -> StateGraph:
        """
        Build the LangGraph workflow.
        
        Returns:
            Compiled state graph
        """
        # Create state graph
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("classify_intent", agent_nodes.classify_intent)
        workflow.add_node("retrieve_context", agent_nodes.retrieve_context)
        workflow.add_node("call_tool", agent_nodes.call_tool)
        workflow.add_node("generate_answer", agent_nodes.generate_answer)
        
        # Define edges
        workflow.set_entry_point("classify_intent")
        
        # After classification, always retrieve context (it will decide internally if needed)
        workflow.add_edge("classify_intent", "retrieve_context")
        
        # After retrieval, call tools if needed
        workflow.add_edge("retrieve_context", "call_tool")
        
        # After tool call, generate final answer
        workflow.add_edge("call_tool", "generate_answer")
        
        # End after generating answer
        workflow.add_edge("generate_answer", END)
        
        # Compile graph
        compiled_graph = workflow.compile()
        
        logger.info("Graph compiled successfully")
        return compiled_graph
    
    def run(self, query: str, include_sources: bool = True) -> dict:
        """
        Execute the agent workflow.
        
        Args:
            query: User query
            include_sources: Whether to include source documents
        
        Returns:
            Final state dictionary
        """
        try:
            logger.info(f"Running workflow for query: {query[:100]}...")
            
            # Initial state
            initial_state = {
                "query": query,
                "intent": None,
                "retrieved_context": None,
                "context_text": None,
                "tool_name": None,
                "tool_result": None,
                "answer": "",
                "include_sources": include_sources,
                "error": None
            }
            
            # Execute graph
            final_state = self.graph.invoke(initial_state)
            
            logger.info("Workflow execution complete")
            return final_state
            
        except Exception as e:
            logger.error(f"Workflow execution error: {str(e)}")
            return {
                "query": query,
                "intent": "ERROR",
                "answer": f"I apologize, but I encountered an error processing your request: {str(e)}",
                "error": str(e)
            }


# Global instance
agent_workflow = AgentWorkflow()
