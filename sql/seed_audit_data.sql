-- Seed sample audit log for testing
INSERT INTO audit_logs (tenant_id, module_name, action_type, reference_id, performed_by, remarks)
VALUES (1, 'Leave', 'APPROVE', 1, 1001, 'Seeded approval log');
