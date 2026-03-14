"""
Agent node implementations.
Each node performs a specific task in the workflow.
"""
from openai import OpenAI
from app.core.logger import setup_logger
from app.core.config import settings
from app.core.prompts import (
    SYSTEM_PROMPT,
    CLASSIFICATION_PROMPT,
    ANSWER_GENERATION_PROMPT,
    RAG_QUERY_PROMPT
)
from app.agents.state import AgentState
from app.rag.retriever import vector_retriever
from app.tools.calculator import calculator
from app.tools.system_status import system_status

logger = setup_logger(__name__)


class AgentNodes:
    """Collection of node functions for LangGraph workflow."""
    
    def __init__(self):
        """Initialize OpenAI client with OpenRouter compatibility."""
        # OpenRouter requires specific headers
        default_headers = {}
        if "openrouter.ai" in settings.OPENAI_BASE_URL:
            default_headers = {
                "HTTP-Referer": "http://localhost:8000",
                "X-Title": "Enterprise Knowledge Assistant"
            }
        
        self.client = OpenAI(
            api_key=settings.OPENAI_API_KEY,
            base_url=settings.OPENAI_BASE_URL,
            default_headers=default_headers
        )
        self.model = settings.OPENAI_MODEL
        logger.info(f"AgentNodes initialized with model: {self.model}")
    
    def classify_intent(self, state: AgentState) -> AgentState:
        """
        Classify user query intent.
        
        Args:
            state: Current agent state
        
        Returns:
            Updated state with intent classification
        """
        try:
            query = state["query"]
            logger.info(f"Classifying intent for query: {query[:100]}...")
            
            prompt = CLASSIFICATION_PROMPT.format(query=query)
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=50
            )
            
            intent = response.choices[0].message.content.strip()
            
            # Normalize intent
            intent_upper = intent.upper()
            if "KNOWLEDGE" in intent_upper or "RETRIEVAL" in intent_upper:
                intent = "KNOWLEDGE_RETRIEVAL"
            elif "CALCULATION" in intent_upper or "CALCULATE" in intent_upper:
                intent = "CALCULATION"
            elif "SYSTEM" in intent_upper or "STATUS" in intent_upper:
                intent = "SYSTEM_STATUS"
            else:
                intent = "GENERAL"
            
            logger.info(f"Classified intent: {intent}")
            state["intent"] = intent
            
            return state
            
        except Exception as e:
            logger.error(f"Error classifying intent: {str(e)}")
            state["intent"] = "GENERAL"
            state["error"] = f"Classification error: {str(e)}"
            return state
    
    def retrieve_context(self, state: AgentState) -> AgentState:
        """
        Retrieve relevant context using RAG.
        
        Args:
            state: Current agent state
        
        Returns:
            Updated state with retrieved context
        """
        try:
            query = state["query"]
            intent = state.get("intent", "")
            
            # Only retrieve for knowledge queries or when needed
            if intent == "KNOWLEDGE_RETRIEVAL" or "policy" in query.lower() or "procedure" in query.lower():
                logger.info(f"Retrieving context for query: {query[:100]}...")
                
                results = vector_retriever.retrieve(query)
                
                if results:
                    # Format context
                    context_parts = []
                    for i, result in enumerate(results, 1):
                        source = result["metadata"].get("source", "Unknown")
                        content = result["content"]
                        context_parts.append(f"[Source {i}: {source}]\n{content}")
                    
                    context_text = "\n\n".join(context_parts)
                    
                    state["retrieved_context"] = results
                    state["context_text"] = context_text
                    
                    logger.info(f"Retrieved {len(results)} context chunks")
                else:
                    logger.info("No relevant context found")
                    state["retrieved_context"] = []
                    state["context_text"] = "No relevant context found."
            else:
                logger.info(f"Skipping retrieval for intent: {intent}")
                state["retrieved_context"] = []
                state["context_text"] = ""
            
            return state
            
        except Exception as e:
            logger.error(f"Error retrieving context: {str(e)}")
            state["error"] = f"Retrieval error: {str(e)}"
            state["retrieved_context"] = []
            state["context_text"] = ""
            return state
    
    def call_tool(self, state: AgentState) -> AgentState:
        """
        Call appropriate tool based on intent.
        
        Args:
            state: Current agent state
        
        Returns:
            Updated state with tool results
        """
        try:
            intent = state.get("intent", "")
            query = state["query"]
            
            logger.info(f"Checking if tool call needed for intent: {intent}")
            
            if intent == "CALCULATION" and settings.ENABLE_TOOL_CALCULATOR:
                logger.info("Calling calculator tool")
                result = calculator.calculate(query)
                state["tool_name"] = "calculator"
                state["tool_result"] = result
                
            elif intent == "SYSTEM_STATUS" and settings.ENABLE_TOOL_SYSTEM_STATUS:
                logger.info("Calling system status tool")
                result = system_status.get_status()
                state["tool_name"] = "system_status"
                state["tool_result"] = result
                
            else:
                logger.info("No tool call needed")
                state["tool_name"] = None
                state["tool_result"] = None
            
            return state
            
        except Exception as e:
            logger.error(f"Error calling tool: {str(e)}")
            state["error"] = f"Tool error: {str(e)}"
            state["tool_name"] = None
            state["tool_result"] = None
            return state
    
    def generate_answer(self, state: AgentState) -> AgentState:
        """
        Generate final answer using LLM.
        
        Args:
            state: Current agent state
        
        Returns:
            Updated state with final answer
        """
        try:
            query = state["query"]
            intent = state.get("intent", "GENERAL")
            context = state.get("context_text", "")
            tool_result = state.get("tool_result", {})
            
            logger.info("Generating final answer")
            
            # Format tool results
            tool_results_text = ""
            if tool_result:
                if isinstance(tool_result, dict):
                    if "formatted" in tool_result:
                        tool_results_text = tool_result["formatted"]
                    else:
                        tool_results_text = str(tool_result)
                else:
                    tool_results_text = str(tool_result)
            
            # Choose prompt based on intent
            if intent == "KNOWLEDGE_RETRIEVAL" and context:
                prompt = RAG_QUERY_PROMPT.format(
                    context=context,
                    query=query
                )
            else:
                prompt = ANSWER_GENERATION_PROMPT.format(
                    query=query,
                    context=context or "No context available.",
                    tool_results=tool_results_text or "No tool results."
                )
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=settings.LLM_TEMPERATURE,
                max_tokens=settings.LLM_MAX_TOKENS
            )
            
            answer = response.choices[0].message.content.strip()
            state["answer"] = answer
            
            logger.info("Answer generated successfully")
            
            return state
            
        except Exception as e:
            logger.error(f"Error generating answer: {str(e)}")
            state["answer"] = f"I apologize, but I encountered an error generating the answer: {str(e)}"
            state["error"] = f"Generation error: {str(e)}"
            return state


# Global instance
agent_nodes = AgentNodes()
