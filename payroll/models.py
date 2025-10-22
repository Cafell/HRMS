from sqlalchemy import Column, Integer, Date, String, ForeignKey, DateTime, DECIMAL
from sqlalchemy.sql import func
from common.db import Base

class PayrollRun(Base):
    __tablename__ = 'payroll_runs'
    run_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey('tenants.tenant_id'))
    period_start = Column(Date)
    period_end = Column(Date)
    status = Column(String(50))
    processed_at = Column(DateTime)

class PayrollDetail(Base):
    __tablename__ = 'payroll_details'
    detail_id = Column(Integer, primary_key=True, index=True)
    run_id = Column(Integer, ForeignKey('payroll_runs.run_id'))
    emp_id = Column(Integer, ForeignKey('employees.emp_id'))
    gross_amount = Column(DECIMAL(12,2))
    total_deductions = Column(DECIMAL(12,2))
    net_amount = Column(DECIMAL(12,2))
    created_at = Column(DateTime, server_default=func.now())
