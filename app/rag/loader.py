"""
Document loader for RAG pipeline.
Handles loading various document formats.
"""
import os
from typing import List, Dict
from pathlib import Path
from app.core.logger import setup_logger
from app.core.config import settings

logger = setup_logger(__name__)


class DocumentLoader:
    """Load documents from the data directory."""
    
    def __init__(self, data_dir: str = None):
        """
        Initialize document loader.
        
        Args:
            data_dir: Directory containing documents
        """
        self.data_dir = data_dir or settings.DATA_DIR
        logger.info(f"DocumentLoader initialized with directory: {self.data_dir}")
    
    def load_documents(self, file_path: str = None) -> List[Dict[str, str]]:
        """
        Load documents from directory or specific file.
        
        Args:
            file_path: Optional specific file to load
        
        Returns:
            List of document dictionaries with content and metadata
        """
        documents = []
        
        try:
            if file_path:
                # Load specific file
                documents.append(self._load_file(file_path))
            else:
                # Load all files from directory
                if not os.path.exists(self.data_dir):
                    logger.warning(f"Data directory not found: {self.data_dir}")
                    return documents
                
                for file_name in os.listdir(self.data_dir):
                    file_full_path = os.path.join(self.data_dir, file_name)
                    
                    if os.path.isfile(file_full_path):
                        try:
                            doc = self._load_file(file_full_path)
                            documents.append(doc)
                        except Exception as e:
                            logger.error(f"Error loading file {file_name}: {str(e)}")
                            continue
            
            logger.info(f"Loaded {len(documents)} documents")
            return documents
            
        except Exception as e:
            logger.error(f"Error loading documents: {str(e)}")
            raise
    
    def _load_file(self, file_path: str) -> Dict[str, str]:
        """
        Load a single file.
        
        Args:
            file_path: Path to file
        
        Returns:
            Document dictionary
        """
        # Support .txt, .md files
        supported_extensions = ['.txt', '.md']
        file_ext = Path(file_path).suffix.lower()
        
        if file_ext not in supported_extensions:
            logger.warning(f"Unsupported file type: {file_ext}")
            raise ValueError(f"Unsupported file type: {file_ext}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return {
            "content": content,
            "metadata": {
                "source": os.path.basename(file_path),
                "file_path": file_path
            }
        }


# Global instance
document_loader = DocumentLoader()
