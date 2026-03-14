"""
System status tool for monitoring application health.
"""
import psutil
import os
from datetime import datetime
from app.core.logger import setup_logger
from app.core.config import settings

logger = setup_logger(__name__)


class SystemStatus:
    """Tool for checking system and application health."""
    
    @staticmethod
    def get_status() -> dict:
        """
        Get comprehensive system status.
        
        Returns:
            Dictionary with system metrics and health information
        """
        try:
            logger.info("Checking system status")
            
            # CPU usage
            cpu_percent = psutil.cpu_percent(interval=1)
            
            # Memory usage
            memory = psutil.virtual_memory()
            memory_percent = memory.percent
            memory_available_gb = memory.available / (1024 ** 3)
            
            # Disk usage
            disk = psutil.disk_usage('/')
            disk_percent = disk.percent
            disk_free_gb = disk.free / (1024 ** 3)
            
            # Process info
            process = psutil.Process(os.getpid())
            process_memory_mb = process.memory_info().rss / (1024 ** 2)
            
            # Vector store check
            vector_store_exists = os.path.exists(settings.VECTOR_DB_PATH)
            
            # Determine overall status
            status = "healthy"
            if cpu_percent > 90 or memory_percent > 90 or disk_percent > 90:
                status = "warning"
            if cpu_percent > 95 or memory_percent > 95 or disk_percent > 95:
                status = "critical"
            
            result = {
                "status": status,
                "timestamp": datetime.utcnow().isoformat(),
                "components": {
                    "cpu": {
                        "usage_percent": round(cpu_percent, 2),
                        "status": "healthy" if cpu_percent < 80 else "warning"
                    },
                    "memory": {
                        "usage_percent": round(memory_percent, 2),
                        "available_gb": round(memory_available_gb, 2),
                        "status": "healthy" if memory_percent < 80 else "warning"
                    },
                    "disk": {
                        "usage_percent": round(disk_percent, 2),
                        "free_gb": round(disk_free_gb, 2),
                        "status": "healthy" if disk_percent < 80 else "warning"
                    },
                    "application": {
                        "process_memory_mb": round(process_memory_mb, 2),
                        "vector_store_initialized": vector_store_exists,
                        "status": "healthy" if vector_store_exists else "warning"
                    }
                }
            }
            
            logger.info(f"System status: {status}")
            return result
            
        except Exception as e:
            logger.error(f"Error checking system status: {str(e)}")
            return {
                "status": "error",
                "timestamp": datetime.utcnow().isoformat(),
                "error": str(e),
                "components": {}
            }


# Global instance
system_status = SystemStatus()
