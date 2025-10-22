from sqlalchemy import Column, Integer, String, Date, ForeignKey, DateTime, Numeric, Boolean, Text
from sqlalchemy.sql import func
from common.db import Base

class Tenant(Base):
    __tablename__ = "tenants"
    tenant_id = Column(Integer, primary_key=True, index=True)
    tenant_name = Column(String(150), nullable=False)

class Department(Base):
    __tablename__ = "departments"
    dept_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey("tenants.tenant_id"), nullable=False)
    dept_name = Column(String(100), nullable=False)

class Designation(Base):
    __tablename__ = "designations"
    designation_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey("tenants.tenant_id"), nullable=False)
    designation_name = Column(String(100), nullable=False)

class Employee(Base):
    __tablename__ = "employees"
    emp_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey("tenants.tenant_id"), nullable=False)
    employee_code = Column(String(50), unique=True, nullable=False)
    first_name = Column(String(100))
    last_name = Column(String(100))
    email = Column(String(150))
    dept_id = Column(Integer, ForeignKey("departments.dept_id"), nullable=True)
    designation_id = Column(Integer, ForeignKey("designations.designation_id"), nullable=True)
    join_date = Column(Date, nullable=True)
    status = Column(String(20), default="active")
    created_at = Column(DateTime, server_default=func.now())

class SalaryStructure(Base):
    __tablename__ = "salary_structure"
    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey("tenants.tenant_id"), nullable=False)
    employee_id = Column(Integer, ForeignKey("employees.emp_id"), nullable=False)
    basic_salary = Column(Numeric(12,2), default=0)
    hra_percentage = Column(Numeric(5,2), default=0)
    transport_allowance = Column(Numeric(12,2), default=0)
    other_allowances = Column(Numeric(12,2), default=0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())

class LeaveBalance(Base):
    __tablename__ = "leave_balance"
    balance_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey("tenants.tenant_id"), nullable=False)
    emp_id = Column(Integer, ForeignKey("employees.emp_id"), nullable=False)
    leave_type_id = Column(Integer, nullable=False)
    balance = Column(Numeric(8,2), default=0)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

class LeavePolicy(Base):
    __tablename__ = "leave_policy"
    policy_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey("tenants.tenant_id"), nullable=False)
    leave_type_id = Column(Integer, nullable=False)
    accrual_per_month = Column(Numeric(6,2), default=0)  # days per month
    max_balance = Column(Numeric(8,2), default=0)
    carry_forward_limit = Column(Numeric(8,2), default=0)
    probation_months = Column(Integer, default=0)
    effective_from = Column(Date, nullable=True)
    created_at = Column(DateTime, server_default=func.now())

class StatutoryRule(Base):
    __tablename__ = "statutory_rules"
    rule_id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey("tenants.tenant_id"), nullable=True)
    country = Column(String(50), nullable=False)
    pf_employee_percent = Column(Numeric(5,2), default=0)
    pf_employer_percent = Column(Numeric(5,2), default=0)
    esi_employee_percent = Column(Numeric(5,2), default=0)
    esi_employer_percent = Column(Numeric(5,2), default=0)
    tds_threshold = Column(Numeric(12,2), nullable=True)
    created_at = Column(DateTime, server_default=func.now())

class NotificationLog(Base):
    __tablename__ = "notification_logs"
    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey("tenants.tenant_id"), nullable=True)
    to_address = Column(String(200))
    subject = Column(String(300))
    body = Column(Text)
    medium = Column(String(50))  # email, sms, in-app
    status = Column(String(50), default='pending')
    created_at = Column(DateTime, server_default=func.now())
    processed_at = Column(DateTime, nullable=True)

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey("tenants.tenant_id"), nullable=False)
    module_name = Column(String(50), nullable=False)
    action_type = Column(String(50), nullable=False)
    reference_id = Column(Integer, nullable=True)
    performed_by = Column(Integer, nullable=True)  # user id or admin id
    performed_at = Column(DateTime, server_default=func.now())
    old_value = Column(String(2000), nullable=True)
    new_value = Column(String(2000), nullable=True)
    remarks = Column(Text, nullable=True)
    ip_address = Column(String(45), nullable=True)
    user_agent = Column(Text, nullable=True)
