import asyncio
from common.logger import get_logger
from common.config import settings
import aiosmtplib
from email.message import EmailMessage
from common.db import AsyncSessionLocal
from core_hr.models import NotificationLog
from sqlalchemy.ext.asyncio import AsyncSession

logger = get_logger("notifications")

async def send_email(to_address: str, subject: str, body: str, tenant_id: int = None):
    smtp_host = settings.smtp_host
    smtp_port = settings.smtp_port
    smtp_user = settings.smtp_user
    smtp_pass = settings.smtp_pass

    # persist notification
    async with AsyncSessionLocal() as session:
        nl = NotificationLog(tenant_id=tenant_id, to_address=to_address, subject=subject, body=body, medium='email', status='pending')
        session.add(nl)
        await session.commit()
        await session.refresh(nl)
        nid = nl.id

    if not smtp_host:
        logger.info(f"SMTP not configured — logging notification to file for {to_address}: {subject}")
        async with AsyncSessionLocal() as session:
            nl = await session.get(NotificationLog, nid)
            nl.status = 'logged'
            session.add(nl)
            await session.commit()
        return False

    msg = EmailMessage()
    msg["From"] = smtp_user or "noreply@example.com"
    msg["To"] = to_address
    msg["Subject"] = subject
    msg.set_content(body)

    try:
        await aiosmtplib.send(msg, hostname=smtp_host, port=int(smtp_port or 587), username=smtp_user, password=smtp_pass, start_tls=True)
        async with AsyncSessionLocal() as session:
            nl = await session.get(NotificationLog, nid)
            nl.status = 'sent'
            session.add(nl)
            await session.commit()
        return True
    except Exception as e:
        logger.exception("Failed to send email")
        async with AsyncSessionLocal() as session:
            nl = await session.get(NotificationLog, nid)
            nl.status = 'failed'
            session.add(nl)
            await session.commit()
        return False
