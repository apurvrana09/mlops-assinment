"""
Embedding generation using OpenAI.
"""
from typing import List
from openai import OpenAI
from app.core.logger import setup_logger
from app.core.config import settings

logger = setup_logger(__name__)


class EmbeddingGenerator:
    """Generate embeddings using OpenAI API."""
    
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
        self.model = settings.EMBEDDING_MODEL
        logger.info(f"EmbeddingGenerator initialized with model: {self.model}")
    
    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for a list of texts.
        
        Args:
            texts: List of text strings
        
        Returns:
            List of embedding vectors
        """
        try:
            logger.info(f"Generating embeddings for {len(texts)} texts")
            
            # OpenAI API call
            response = self.client.embeddings.create(
                model=self.model,
                input=texts
            )
            
            embeddings = [item.embedding for item in response.data]
            logger.info(f"Generated {len(embeddings)} embeddings")
            
            return embeddings
            
        except Exception as e:
            logger.error(f"Error generating embeddings: {str(e)}")
            raise
    
    def generate_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for a single text.
        
        Args:
            text: Text string
        
        Returns:
            Embedding vector
        """
        embeddings = self.generate_embeddings([text])
        return embeddings[0]


# Global instance
embedding_generator = EmbeddingGenerator()
