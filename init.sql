CREATE TABLE IF NOT EXISTS security_alerts (
    id SERIAL PRIMARY KEY,
    source_ip VARCHAR(45) NOT NULL,
    threat_type VARCHAR(100) NOT NULL,
    severity VARCHAR(20) NOT NULL CHECK (severity IN ('Low', 'Medium', 'High')),
    status VARCHAR(20) NOT NULL DEFAULT 'Active',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO security_alerts (source_ip, threat_type, severity, status) VALUES
('185.220.101.4', 'SSH Brute Force Attempt', 'High', 'Active'),
('45.33.32.156', 'Port Scan Detected (Nmap)', 'Medium', 'Active'),
('10.0.14.22', 'Outdated TLS Certificate', 'Low', 'Resolved');
