from sqlalchemy import Column, Integer, Date, Time, String, ForeignKey, Boolean, DateTime, Text
from sqlalchemy.sql import func
from common.db import Base

class Shift(Base):
    __tablename__ = 'shift_master'
    shift_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey('tenants.tenant_id'), nullable=False)
    shift_name = Column(String(100))
    start_time = Column(Time)
    end_time = Column(Time)
    grace_minutes = Column(Integer, default=5)
    working_hours = Column(Integer, default=9)

class Attendance(Base):
    __tablename__ = 'attendance_records'
    attendance_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey('tenants.tenant_id'))
    emp_id = Column(Integer, ForeignKey('employees.emp_id'))
    attendance_date = Column(Date, nullable=False)
    check_in = Column(DateTime)
    check_out = Column(DateTime)
    status = Column(String(20))
    total_hours = Column(String(20))
    created_at = Column(DateTime, server_default=func.now())

class Holiday(Base):
    __tablename__ = 'holidays'
    holiday_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey('tenants.tenant_id'), nullable=False)
    holiday_date = Column(Date, nullable=False)
    name = Column(String(200))
    created_at = Column(DateTime, server_default=func.now())

class EmployeeShiftAssignment(Base):
    __tablename__ = 'employee_shift_assignments'
    assign_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey('tenants.tenant_id'), nullable=False)
    emp_id = Column(Integer, ForeignKey('employees.emp_id'), nullable=False)
    shift_id = Column(Integer, ForeignKey('shift_master.shift_id'), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=True)
    created_at = Column(DateTime, server_default=func.now())

class AttendanceException(Base):
    __tablename__ = 'attendance_exceptions'
    exception_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey('tenants.tenant_id'), nullable=False)
    emp_id = Column(Integer, ForeignKey('employees.emp_id'), nullable=False)
    attendance_date = Column(Date, nullable=False)
    exception_type = Column(String(100))  # Late, EarlyLeaving, Absent, HalfDay
    remarks = Column(String(500))
    created_at = Column(DateTime, server_default=func.now())

class AttendanceCorrection(Base):
    __tablename__ = 'attendance_corrections'
    correction_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey('tenants.tenant_id'), nullable=False)
    emp_id = Column(Integer, ForeignKey('employees.emp_id'), nullable=False)
    attendance_date = Column(Date, nullable=False)
    requested_check_in = Column(DateTime, nullable=True)
    requested_check_out = Column(DateTime, nullable=True)
    reason = Column(String(500))
    status = Column(String(50), default='Pending')  # Pending, Approved, Rejected
    created_at = Column(DateTime, server_default=func.now())
