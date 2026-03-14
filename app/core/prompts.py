"""
LLM prompt templates for the agent.
Centralized prompt management for consistency.
"""

SYSTEM_PROMPT = """You are an Enterprise Knowledge Assistant designed to help employees find information and perform tasks.

Your capabilities:
1. Answer questions using retrieved context from company documents
2. Perform calculations using the calculator tool
3. Check system status using the system status tool
4. Combine multiple sources of information to provide comprehensive answers

Guidelines:
- Be professional and concise
- Always cite sources when using retrieved context
- Acknowledge when you don't have enough information
- Use tools when appropriate
- Provide clear, actionable answers

Remember: You serve employees of the organization and should prioritize accuracy and helpfulness."""


CLASSIFICATION_PROMPT = """Classify the user's intent into ONE of these categories:

1. KNOWLEDGE_RETRIEVAL: Questions about policies, procedures, guidelines, or information in documents
2. CALCULATION: Math calculations, percentages, financial computations
3. SYSTEM_STATUS: Checking system health, server status, application status
4. GENERAL: Greetings, general chat, unclear intent

User Query: {query}

Classification (respond with only the category name):"""


ANSWER_GENERATION_PROMPT = """Based on the following information, provide a helpful and accurate answer to the user's question.

User Question: {query}

Retrieved Context:
{context}

Tool Results:
{tool_results}

Instructions:
- Use the retrieved context if relevant
- Incorporate tool results if available
- Be concise and professional
- Cite sources when applicable
- If information is insufficient, acknowledge limitations

Answer:"""


RAG_QUERY_PROMPT = """Answer the question based on the following context from company documents.

Context:
{context}

Question: {query}

Instructions:
- Only use information from the provided context
- Cite specific documents when possible
- If the context doesn't contain relevant information, say so clearly
- Be specific and accurate

Answer:"""
