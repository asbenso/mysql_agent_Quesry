from typing import Any, Dict
from decimal import Decimal
from datetime import date, datetime
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from .config import settings

_engine: Engine | None = None

def get_engine() -> Engine:
    global _engine
    if _engine is None:
        _engine = create_engine(settings.resolved_database_url(), pool_pre_ping=True)
    return _engine

def _serialize_value(value: Any) -> Any:
    """Convert non-JSON-serializable types to JSON-compatible types."""
    if isinstance(value, Decimal):
        return float(value)
    elif isinstance(value, (date, datetime)):
        return value.isoformat()
    return value

def run_sql(sql: str, params: Dict[str, Any] | None = None) -> Dict[str, Any]:
    engine = get_engine()
    with engine.connect() as conn:
        result = conn.execute(text(sql), params or {})
        rows = result.fetchmany(settings.max_rows)
        cols = list(result.keys())
    
    # Convert Decimal and datetime objects to JSON-serializable types
    serialized_rows = [
        [_serialize_value(v) for v in row] 
        for row in rows
    ]
    
    return {"columns": cols, "rows": serialized_rows}
