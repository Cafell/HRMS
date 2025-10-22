from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text, select, update
from attendance.models import Attendance, Shift, Holiday, EmployeeShiftAssignment, AttendanceException, AttendanceCorrection
from sqlalchemy.exc import NoResultFound

class AttendanceRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def mark_attendance(self, payload: dict):
        attendance = Attendance(**payload)
        self.db.add(attendance)
        await self.db.commit()
        await self.db.refresh(attendance)
        return attendance

    async def get_by_emp(self, tenant_id: int, emp_id: int):
        q = text("""SELECT * FROM attendance_records WHERE tenant_id = :tenant_id AND emp_id = :emp_id ORDER BY attendance_date DESC LIMIT 100""")
        res = await self.db.execute(q, {"tenant_id": tenant_id, "emp_id": emp_id})
        return [dict(r) for r in res.mappings().all()]

    async def get_shift_for_emp(self, tenant_id:int, emp_id:int, on_date):
        q = await self.db.execute(select(EmployeeShiftAssignment).where(EmployeeShiftAssignment.tenant_id==tenant_id, EmployeeShiftAssignment.emp_id==emp_id).order_by(EmployeeShiftAssignment.start_date.desc()))
        row = q.scalars().first()
        if row:
            s = await self.db.execute(select(Shift).where(Shift.shift_id==row.shift_id))
            srow = s.scalars().first()
            return srow
        q2 = await self.db.execute(select(Shift).where(Shift.tenant_id==tenant_id).limit(1))
        return q2.scalars().first()

    async def get_attendance_between(self, tenant_id:int, emp_id:int, from_date, to_date):
        q = text("""SELECT * FROM attendance_records WHERE tenant_id=:tenant_id AND emp_id=:emp_id AND attendance_date BETWEEN :from_date AND :to_date""")
        res = await self.db.execute(q, {"tenant_id": tenant_id, "emp_id": emp_id, "from_date": from_date, "to_date": to_date})
        return [dict(r) for r in res.mappings().all()]

    async def create_correction_request(self, payload: dict):
        ac = AttendanceCorrection(**payload)
        self.db.add(ac)
        await self.db.commit()
        await self.db.refresh(ac)
        return ac

    async def list_corrections(self, tenant_id:int, emp_id:int):
        q = await self.db.execute(text("SELECT * FROM attendance_corrections WHERE tenant_id=:tenant_id AND emp_id=:emp_id ORDER BY created_at DESC""), {'tenant_id': tenant_id, 'emp_id': emp_id})
        return [dict(r) for r in q.mappings().all()]

    async def add_exception(self, payload: dict):
        ae = AttendanceException(**payload)
        self.db.add(ae)
        await self.db.commit()
        await self.db.refresh(ae)
        return ae

    async def approve_correction(self, correction_id:int, approved:bool):
        q = await self.db.execute(select(AttendanceCorrection).where(AttendanceCorrection.correction_id==correction_id))
        ac = q.scalars().first()
        if not ac:
            raise NoResultFound('Correction request not found')
        ac.status = 'Approved' if approved else 'Rejected'
        self.db.add(ac)
        await self.db.commit()
        await self.db.refresh(ac)
        return ac
