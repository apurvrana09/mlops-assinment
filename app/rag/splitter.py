"""
Text splitter for chunking documents.
Implements RecursiveCharacterTextSplitter-like logic.
"""
from typing import List, Dict
from app.core.logger import setup_logger
from app.core.config import settings

logger = setup_logger(__name__)


class TextSplitter:
    """Split text into chunks with overlap."""
    
    def __init__(self, chunk_size: int = None, chunk_overlap: int = None):
        """
        Initialize text splitter.
        
        Args:
            chunk_size: Maximum chunk size in characters
            chunk_overlap: Overlap between chunks
        """
        self.chunk_size = chunk_size or settings.CHUNK_SIZE
        self.chunk_overlap = chunk_overlap or settings.CHUNK_OVERLAP
        
        logger.info(f"TextSplitter initialized: chunk_size={self.chunk_size}, overlap={self.chunk_overlap}")
    
    def split_documents(self, documents: List[Dict[str, str]]) -> List[Dict[str, str]]:
        """
        Split documents into chunks.
        
        Args:
            documents: List of document dictionaries
        
        Returns:
            List of chunk dictionaries with metadata
        """
        chunks = []
        
        for doc in documents:
            content = doc["content"]
            metadata = doc["metadata"]
            
            doc_chunks = self._split_text(content)
            
            for i, chunk_text in enumerate(doc_chunks):
                chunk = {
                    "content": chunk_text,
                    "metadata": {
                        **metadata,
                        "chunk_id": i,
                        "total_chunks": len(doc_chunks)
                    }
                }
                chunks.append(chunk)
        
        logger.info(f"Split {len(documents)} documents into {len(chunks)} chunks")
        return chunks
    
    def _split_text(self, text: str) -> List[str]:
        """
        Split text into chunks with overlap.
        
        Args:
            text: Text to split
        
        Returns:
            List of text chunks
        """
        if len(text) <= self.chunk_size:
            return [text]
        
        chunks = []
        start = 0
        
        while start < len(text):
            # Calculate end position
            end = start + self.chunk_size
            
            # If not the last chunk, try to break at sentence or word boundary
            if end < len(text):
                # Look for sentence boundary (. ! ?)
                for sep in ['. ', '! ', '? ', '\n\n', '\n']:
                    last_sep = text.rfind(sep, start, end)
                    if last_sep != -1:
                        end = last_sep + len(sep)
                        break
                else:
                    # Look for word boundary
                    last_space = text.rfind(' ', start, end)
                    if last_space != -1:
                        end = last_space
            
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            
            # Move start position with overlap
            start = end - self.chunk_overlap if end < len(text) else end
        
        return chunks


# Global instance
text_splitter = TextSplitter()
