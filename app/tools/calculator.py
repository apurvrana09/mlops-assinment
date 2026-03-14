"""
Calculator tool for performing mathematical calculations.
"""
import re
from app.core.logger import setup_logger

logger = setup_logger(__name__)


class Calculator:
    """Simple calculator tool for basic math operations."""
    
    @staticmethod
    def calculate(expression: str) -> dict:
        """
        Evaluate a mathematical expression.
        
        Args:
            expression: Math expression (supports +, -, *, /, %, percentages)
        
        Returns:
            Dictionary with result and status
        """
        try:
            logger.info(f"Calculating expression: {expression}")
            
            # Handle percentage expressions like "18% of 4500"
            percentage_pattern = r'(\d+\.?\d*)%\s+of\s+(\d+\.?\d*)'
            percentage_match = re.search(percentage_pattern, expression, re.IGNORECASE)
            
            if percentage_match:
                percent = float(percentage_match.group(1))
                value = float(percentage_match.group(2))
                result = (percent / 100) * value
                
                logger.info(f"Percentage calculation: {percent}% of {value} = {result}")
                return {
                    "success": True,
                    "expression": expression,
                    "result": str(result),
                    "formatted": f"{percent}% of {value} = {result}"
                }
            
            # Handle basic expressions
            # Security: Only allow safe characters
            safe_expression = re.sub(r'[^0-9+\-*/().\s]', '', expression)
            
            if not safe_expression:
                raise ValueError("Invalid expression")
            
            # Evaluate the expression
            result = eval(safe_expression)
            
            logger.info(f"Calculation result: {safe_expression} = {result}")
            return {
                "success": True,
                "expression": expression,
                "result": str(result),
                "formatted": f"{safe_expression} = {result}"
            }
            
        except Exception as e:
            logger.error(f"Calculation error: {str(e)}")
            return {
                "success": False,
                "expression": expression,
                "result": None,
                "error": str(e),
                "formatted": f"Error calculating '{expression}': {str(e)}"
            }


# Global instance
calculator = Calculator()
