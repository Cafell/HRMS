from attendance.repositories.attendance_repository import AttendanceRepository
from datetime import datetime, timedelta, time
from dateutil import parser
import asyncio
from common.notifications import send_email
from common.logger import log_audit

class AttendanceService:
    def __init__(self, db):
        self.repo = AttendanceRepository(db)
        self.db = db

    async def mark_attendance(self, payload):
        check_in = payload.get('check_in')
        check_out = payload.get('check_out')
        if isinstance(check_in, str):
            check_in = parser.isoparse(check_in)
        if isinstance(check_out, str) and check_out:
            check_out = parser.isoparse(check_out)
        total_hours = None
        status = payload.get('status') or 'Present'
        if check_in and check_out:
            delta = check_out - check_in
            total_hours = round(delta.total_seconds() / 3600, 2)
        payload['total_hours'] = total_hours
        att = await self.repo.mark_attendance(payload)
        shift = await self.repo.get_shift_for_emp(payload.get('tenant_id'), payload.get('emp_id'), payload.get('attendance_date'))
        if shift and check_in:
            if check_in.time() > shift.start_time:
                await self.repo.add_exception({
                    'tenant_id': payload.get('tenant_id'),
                    'emp_id': payload.get('emp_id'),
                    'attendance_date': payload.get('attendance_date'),
                    'exception_type': 'Late',
                    'remarks': 'Auto-detected late arrival'
                })
        return att

    async def request_correction(self, payload):
        return await self.repo.create_correction_request(payload)

    async def list_corrections(self, tenant_id, emp_id):
        return await self.repo.list_corrections(tenant_id, emp_id)

    async def approve_correction(self, correction_id:int, approver_email:str, approved:bool):
        ac = await self.repo.approve_correction(correction_id, approved)
        async with self.db as session:
            res = await session.execute("SELECT email FROM employees WHERE emp_id=(SELECT emp_id FROM attendance_corrections WHERE correction_id=:cid)", {'cid': correction_id})
            row = res.mappings().first()
            email = row.get('email') if row else None
        subject = f"Attendance correction request #{correction_id} {'Approved' if approved else 'Rejected'}"
        body = f"Your attendance correction request has been {'approved' if approved else 'rejected'}.\nRegards,"
        # audit log for correction approval/rejection
        try:
            await log_audit(ac.tenant_id, 'Attendance', 'APPROVE' if approved else 'REJECT', reference_id=ac.correction_id, performed_by=None, remarks='Correction ' + ('approved' if approved else 'rejected'))
        except Exception:
            pass
        if email:
            asyncio.create_task(send_email(email, subject, body))
        return ac
