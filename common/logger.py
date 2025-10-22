import logging
from common.config import settings
from common.db import AsyncSessionLocal
from sqlalchemy import text
from common.logger import get_logger as _get_logger  # temp for typing

def get_logger(name: str):
    level = getattr(logging, settings.log_level.upper(), logging.INFO)
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )
    return logging.getLogger(name)

# async audit logger
async def log_audit(tenant_id: int, module_name: str, action_type: str,
                    reference_id: int = None, performed_by: int = None,
                    remarks: str = None, ip_address: str = None, user_agent: str = None):
    """Insert a lightweight audit log record (action + remarks)."""
    sql = text("""
        INSERT INTO audit_logs (tenant_id, module_name, action_type, reference_id, performed_by, remarks, ip_address, user_agent)
        VALUES (:tenant_id, :module_name, :action_type, :reference_id, :performed_by, :remarks, :ip_address, :user_agent)
    """)
    async with AsyncSessionLocal() as session:
        await session.execute(sql, {
            'tenant_id': tenant_id,
            'module_name': module_name,
            'action_type': action_type,
            'reference_id': reference_id,
            'performed_by': performed_by,
            'remarks': remarks,
            'ip_address': ip_address,
            'user_agent': user_agent
        })
        await session.commit()
