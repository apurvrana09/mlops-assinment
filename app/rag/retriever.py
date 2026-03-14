"""
Vector retriever using FAISS.
"""
import os
import pickle
from typing import List, Dict, Optional
import faiss
import numpy as np
from app.core.logger import setup_logger
from app.core.config import settings
from app.rag.embeddings import embedding_generator

logger = setup_logger(__name__)


class VectorRetriever:
    """FAISS-based vector retriever for similarity search."""
    
    def __init__(self):
        """Initialize vector retriever."""
        self.index = None
        self.chunks = []
        self.dimension = None
        self.index_path = os.path.join(settings.VECTOR_DB_PATH, "faiss.index")
        self.chunks_path = os.path.join(settings.VECTOR_DB_PATH, "chunks.pkl")
        
        logger.info("VectorRetriever initialized")
    
    def create_index(self, chunks: List[Dict[str, str]]):
        """
        Create FAISS index from chunks.
        
        Args:
            chunks: List of chunk dictionaries with content and metadata
        """
        try:
            logger.info(f"Creating FAISS index for {len(chunks)} chunks")
            
            # Extract text content
            texts = [chunk["content"] for chunk in chunks]
            
            # Generate embeddings
            embeddings = embedding_generator.generate_embeddings(texts)
            embeddings_array = np.array(embeddings).astype('float32')
            
            # Create FAISS index
            self.dimension = embeddings_array.shape[1]
            self.index = faiss.IndexFlatL2(self.dimension)
            self.index.add(embeddings_array)
            
            # Store chunks for retrieval
            self.chunks = chunks
            
            logger.info(f"FAISS index created with {self.index.ntotal} vectors, dimension={self.dimension}")
            
            # Save index
            self.save_index()
            
        except Exception as e:
            logger.error(f"Error creating index: {str(e)}")
            raise
    
    def save_index(self):
        """Save FAISS index and chunks to disk."""
        try:
            os.makedirs(settings.VECTOR_DB_PATH, exist_ok=True)
            
            # Save FAISS index
            faiss.write_index(self.index, self.index_path)
            
            # Save chunks
            with open(self.chunks_path, 'wb') as f:
                pickle.dump(self.chunks, f)
            
            logger.info(f"Index saved to {self.index_path}")
            
        except Exception as e:
            logger.error(f"Error saving index: {str(e)}")
            raise
    
    def load_index(self) -> bool:
        """
        Load FAISS index from disk.
        
        Returns:
            True if successful, False otherwise
        """
        try:
            if not os.path.exists(self.index_path) or not os.path.exists(self.chunks_path):
                logger.warning("Index files not found")
                return False
            
            # Load FAISS index
            self.index = faiss.read_index(self.index_path)
            
            # Load chunks
            with open(self.chunks_path, 'rb') as f:
                self.chunks = pickle.load(f)
            
            self.dimension = self.index.d
            
            logger.info(f"Index loaded: {self.index.ntotal} vectors, dimension={self.dimension}")
            return True
            
        except Exception as e:
            logger.error(f"Error loading index: {str(e)}")
            return False
    
    def retrieve(self, query: str, top_k: int = None) -> List[Dict]:
        """
        Retrieve top-k most similar chunks.
        
        Args:
            query: Query text
            top_k: Number of results to return
        
        Returns:
            List of retrieved chunks with scores
        """
        try:
            if self.index is None:
                if not self.load_index():
                    logger.error("No index available for retrieval")
                    return []
            
            top_k = top_k or settings.TOP_K_RESULTS
            
            logger.info(f"Retrieving top-{top_k} results for query: {query[:100]}...")
            
            # Generate query embedding
            query_embedding = embedding_generator.generate_embedding(query)
            query_vector = np.array([query_embedding]).astype('float32')
            
            # Search
            distances, indices = self.index.search(query_vector, top_k)
            
            # Format results
            results = []
            for i, (distance, idx) in enumerate(zip(distances[0], indices[0])):
                if idx < len(self.chunks):
                    chunk = self.chunks[idx]
                    results.append({
                        "content": chunk["content"],
                        "metadata": chunk["metadata"],
                        "score": float(distance),
                        "rank": i + 1
                    })
            
            logger.info(f"Retrieved {len(results)} results")
            return results
            
        except Exception as e:
            logger.error(f"Error during retrieval: {str(e)}")
            return []
    
    def is_initialized(self) -> bool:
        """Check if index is initialized."""
        return self.index is not None or (
            os.path.exists(self.index_path) and os.path.exists(self.chunks_path)
        )


# Global instance
vector_retriever = VectorRetriever()
