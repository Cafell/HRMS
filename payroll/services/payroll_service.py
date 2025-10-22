from payroll.repositories.payroll_repository import PayrollRepository
from attendance.repositories.attendance_repository import AttendanceRepository
from leave.repositories.leave_repository import LeaveRepository
from datetime import date, timedelta
import math

class PayrollService:
    def __init__(self, db):
        self.repo = PayrollRepository(db)
        self.att_repo = AttendanceRepository(db)
        self.leave_repo = LeaveRepository(db)
        self.db = db

    async def create_run(self, payload):
        pr = await self.repo.create_run(payload)
        tenant_id = payload.get('tenant_id')
        period_start = payload.get('period_start')
        period_end = payload.get('period_end')

        # fetch statutory rules
        sr = await self.repo.get_statutory_rule(tenant_id, payload.get('country'))
        pf_emp_rate = float(sr['pf_employee_percent']) if sr and sr.get('pf_employee_percent') else 0.12
        pf_er_rate = float(sr['pf_employer_percent']) if sr and sr.get('pf_employer_percent') else 0.12
        esi_emp_rate = float(sr['esi_employee_percent']) if sr and sr.get('esi_employee_percent') else 0.0075
        esi_er_rate = float(sr['esi_employer_percent']) if sr and sr.get('esi_employer_percent') else 0.0325

        q = await self.repo.db.execute("SELECT employee_id, basic_salary, hra_percentage, transport_allowance, other_allowances FROM salary_structure WHERE tenant_id=:tenant_id AND is_active=1", {'tenant_id': tenant_id})
        rows = q.mappings().all()
        details = []
        for r in rows:
            emp_id = r['employee_id']
            basic = float(r.get('basic_salary') or 0)
            hra_pct = float(r.get('hra_percentage') or 0)
            transport = float(r.get('transport_allowance') or 0)
            other = float(r.get('other_allowances') or 0)
            hra = basic * hra_pct / 100.0
            gross = basic + hra + transport + other

            # attendance and LOP calculation (simplified)
            att_summary = await self.att_repo.get_attendance_between(tenant_id, emp_id, period_start, period_end)
            present_days = sum(1 for a in att_summary if a.get('status')=='Present')
            working_days = 0
            d = date.fromisoformat(period_start) if isinstance(period_start, str) else period_start
            endd = date.fromisoformat(period_end) if isinstance(period_end, str) else period_end
            cur = d
            while cur <= endd:
                if cur.weekday() < 5:
                    working_days += 1
                cur += timedelta(days=1)
            lop_days = max(0, working_days - present_days)
            daily_basic = basic / working_days if working_days>0 else 0
            lop_deduction = daily_basic * lop_days

            pf_emp = round(basic * pf_emp_rate,2)
            pf_er = round(basic * pf_er_rate,2)
            esi_emp = round(gross * esi_emp_rate,2)
            esi_er = round(gross * esi_er_rate,2)

            total_deductions = lop_deduction + pf_emp + esi_emp
            net = gross - total_deductions

            pd = {
                'run_id': pr.run_id,
                'emp_id': emp_id,
                'gross_amount': round(gross,2),
                'total_deductions': round(total_deductions,2),
                'net_amount': round(net,2)
            }
            created = await self.repo.create_detail(pd)
            details.append({
                'detail': created,
                'pf_employee': pf_emp,
                'pf_employer': pf_er,
                'esi_employee': esi_emp,
                'esi_employer': esi_er,
                'lop_days': lop_days
            })
        return {'run': pr, 'details': details}
