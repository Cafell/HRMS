from sqlalchemy import Column, Integer, Date, String, ForeignKey, DateTime, DECIMAL
from sqlalchemy.sql import func
from common.db import Base

class LeaveType(Base):
    __tablename__ = 'leave_types'
    leave_type_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey('tenants.tenant_id'))
    leave_name = Column(String(100))
    max_days_per_year = Column(DECIMAL(6,2))

class LeaveRequest(Base):
    __tablename__ = 'leave_requests'
    leave_request_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey('tenants.tenant_id'))
    emp_id = Column(Integer, ForeignKey('employees.emp_id'))
    leave_type_id = Column(Integer, ForeignKey('leave_types.leave_type_id'))
    start_date = Column(Date)
    end_date = Column(Date)
    total_days = Column(DECIMAL(6,2))
    status = Column(String(50))
    applied_on = Column(DateTime, server_default=func.now())
