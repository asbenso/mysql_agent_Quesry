import re
import logging
from typing import Any, Dict
from .db import run_sql

logger = logging.getLogger(__name__)

SELECT_ONLY = re.compile(r"^\s*select\b", re.IGNORECASE)

# crude but effective blocks for read-only safety
BLOCKLIST = re.compile(
    r"\b(insert|update|delete|drop|alter|truncate|create|grant|revoke)\b",
    re.IGNORECASE
)

def execute_readonly_sql(sql: str) -> Dict[str, Any]:
    """
    Executes a READ-ONLY SQL query (SELECT only) against the MySQL database.
    
    Args:
        sql: The SQL SELECT query to execute
        
    Returns:
        Dictionary with status, SQL query, columns, and rows
    """
    logger.info(f"execute_readonly_sql called with: {sql[:100]}")
    
    if BLOCKLIST.search(sql) or not SELECT_ONLY.match(sql):
        logger.warning(f"Query blocked by safety check: {sql}")
        return {"status": "error", "message": "Only read-only SELECT queries are allowed."}

    # Add LIMIT if missing
    if re.search(r"\blimit\b", sql, re.IGNORECASE) is None:
        sql = sql.rstrip().rstrip(";") + " LIMIT 200;"

    logger.info(f"Executing SQL: {sql}")
    data = run_sql(sql)
    logger.info(f"Query returned {len(data.get('rows', []))} rows")
    return {"status": "success", "sql": sql, **data}



