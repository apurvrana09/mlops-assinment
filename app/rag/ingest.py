"""
Document ingestion pipeline.
Orchestrates loading, chunking, embedding, and indexing.
"""
from app.core.logger import setup_logger
from app.rag.loader import document_loader
from app.rag.splitter import text_splitter
from app.rag.retriever import vector_retriever

logger = setup_logger(__name__)


class IngestionPipeline:
    """End-to-end document ingestion pipeline."""
    
    def __init__(self):
        """Initialize ingestion pipeline."""
        logger.info("IngestionPipeline initialized")
    
    def ingest(self, file_path: str = None, force_reindex: bool = False) -> dict:
        """
        Run the complete ingestion pipeline.
        
        Args:
            file_path: Optional specific file to ingest
            force_reindex: Force reindexing even if index exists
        
        Returns:
            Dictionary with ingestion statistics
        """
        try:
            logger.info("Starting document ingestion pipeline")
            
            # Check if index already exists
            if vector_retriever.is_initialized() and not force_reindex:
                logger.info("Index already exists, loading existing index")
                vector_retriever.load_index()
                return {
                    "status": "success",
                    "message": "Using existing index",
                    "documents_processed": 0,
                    "chunks_created": 0,
                    "reindexed": False
                }
            
            # Step 1: Load documents
            logger.info("Step 1: Loading documents")
            documents = document_loader.load_documents(file_path)
            
            if not documents:
                logger.warning("No documents found to ingest")
                return {
                    "status": "warning",
                    "message": "No documents found",
                    "documents_processed": 0,
                    "chunks_created": 0,
                    "reindexed": False
                }
            
            # Step 2: Split documents into chunks
            logger.info("Step 2: Splitting documents into chunks")
            chunks = text_splitter.split_documents(documents)
            
            # Step 3: Create embeddings and index
            logger.info("Step 3: Creating embeddings and FAISS index")
            vector_retriever.create_index(chunks)
            
            logger.info(f"Ingestion complete: {len(documents)} documents, {len(chunks)} chunks")
            
            return {
                "status": "success",
                "message": "Documents ingested successfully",
                "documents_processed": len(documents),
                "chunks_created": len(chunks),
                "reindexed": True
            }
            
        except Exception as e:
            logger.error(f"Ingestion pipeline failed: {str(e)}")
            raise


# Global instance
ingestion_pipeline = IngestionPipeline()
