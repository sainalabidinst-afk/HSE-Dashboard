-- =============================================
-- HSE LIGHTWEIGHT DATA WAREHOUSE (MVP)
-- Standards: SMKP Minerba · ISO 45001 · ISO 14001
-- Tables: 11 core tables
-- =============================================

CREATE SCHEMA IF NOT EXISTS hse;

-- --- MASTER TABLES ---

CREATE TABLE IF NOT EXISTS hse.site (
    site_id      VARCHAR(20) PRIMARY KEY,
    site_name    VARCHAR(200) NOT NULL,
    site_type    VARCHAR(50),
    status       VARCHAR(20) DEFAULT 'Active',
    created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hse.department (
    dept_id      VARCHAR(20) PRIMARY KEY,
    dept_name    VARCHAR(100) NOT NULL,
    site_id      VARCHAR(20) REFERENCES hse.site(site_id),
    created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hse.employee (
    employee_id  VARCHAR(20) PRIMARY KEY,
    full_name    VARCHAR(200) NOT NULL,
    job_title    VARCHAR(100),
    dept_id      VARCHAR(20) REFERENCES hse.department(dept_id),
    site_id      VARCHAR(20) REFERENCES hse.site(site_id),
    created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hse.contractor (
    contractor_id   VARCHAR(20) PRIMARY KEY,
    contractor_name VARCHAR(200) NOT NULL,
    risk_rating     VARCHAR(20) DEFAULT 'Medium',
    site_id         VARCHAR(20) REFERENCES hse.site(site_id),
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hse.equipment (
    equipment_id   VARCHAR(50) PRIMARY KEY,
    equipment_type VARCHAR(100),
    current_site_id VARCHAR(20) REFERENCES hse.site(site_id),
    next_inspection DATE,
    certification_expiry DATE,
    created_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- --- TRANSACTION TABLES ---

CREATE TABLE IF NOT EXISTS hse.incident (
    incident_id        VARCHAR(30) PRIMARY KEY,
    incident_type      VARCHAR(50),
    incident_category  VARCHAR(100),
    severity_class     VARCHAR(20),
    incident_location  VARCHAR(200),
    incident_date      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    site_id            VARCHAR(20) REFERENCES hse.site(site_id),
    dept_id            VARCHAR(20) REFERENCES hse.department(dept_id),
    case_status        VARCHAR(20) DEFAULT 'Reported',
    root_cause         TEXT,
    corrective_action  TEXT,
    created_at         TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hse.ptw (
    ptw_id        VARCHAR(30) PRIMARY KEY,
    ptw_type      VARCHAR(100),
    ptw_category  VARCHAR(50),
    site_id       VARCHAR(20) REFERENCES hse.site(site_id),
    workstation   VARCHAR(200),
    start_at      TIMESTAMP,
    end_at        TIMESTAMP,
    ptw_status    VARCHAR(20) DEFAULT 'OPEN',
    issued_by     VARCHAR(100),
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hse.training (
    training_id      VARCHAR(30) PRIMARY KEY,
    employee_id      VARCHAR(20) REFERENCES hse.employee(employee_id),
    training_program VARCHAR(200),
    training_date    DATE,
    expiry_date      DATE,
    status           VARCHAR(20) DEFAULT 'Pending',
    created_at       TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hse.inspection (
    inspection_id   VARCHAR(30) PRIMARY KEY,
    equipment_id    VARCHAR(50) REFERENCES hse.equipment(equipment_id),
    site_id         VARCHAR(20) REFERENCES hse.site(site_id),
    inspection_date DATE,
    result          VARCHAR(20),
    inspector       VARCHAR(100),
    notes           TEXT,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hse.observation (
    observation_id VARCHAR(30) PRIMARY KEY,
    site_id        VARCHAR(20) REFERENCES hse.site(site_id),
    observation_date DATE,
    type           VARCHAR(20),
    description    TEXT,
    reporter       VARCHAR(100),
    status         VARCHAR(20) DEFAULT 'Open',
    created_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS hse.environmental (
    env_id            VARCHAR(30) PRIMARY KEY,
    site_id           VARCHAR(20) REFERENCES hse.site(site_id),
    parameter_name    VARCHAR(100),
    reading_value     DECIMAL(15, 4),
    reading_date      DATE,
    threshold_value   DECIMAL(15, 4),
    exceeded          BOOLEAN DEFAULT FALSE,
    monitoring_point  VARCHAR(200),
    created_at        TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- --- INDEXES ---
CREATE INDEX IF NOT EXISTS idx_incident_site ON hse.incident(site_id);
CREATE INDEX IF NOT EXISTS idx_incident_date ON hse.incident(incident_date);
CREATE INDEX IF NOT EXISTS idx_ptw_site ON hse.ptw(site_id);
CREATE INDEX IF NOT EXISTS idx_ptw_status ON hse.ptw(ptw_status);
CREATE INDEX IF NOT EXISTS idx_training_employee ON hse.training(employee_id);
CREATE INDEX IF NOT EXISTS idx_training_expiry ON hse.training(expiry_date);
CREATE INDEX IF NOT EXISTS idx_inspection_site ON hse.inspection(site_id);
CREATE INDEX IF NOT EXISTS idx_observation_site ON hse.observation(site_id);
CREATE INDEX IF NOT EXISTS idx_environmental_site ON hse.environmental(site_id);
CREATE INDEX IF NOT EXISTS idx_environmental_date ON hse.environmental(reading_date);

-- --- VIEWS FOR DASHBOARD ---
CREATE OR REPLACE VIEW hse.v_kpi_summary AS
SELECT
    s.site_id,
    s.site_name,
    COUNT(DISTINCT i.incident_id) FILTER (WHERE i.severity_class = 'Fatal') AS fatality_count,
    COUNT(DISTINCT i.incident_id) AS incident_count,
    COUNT(DISTINCT p.ptw_id) AS ptw_open_count,
    COUNT(DISTINCT t.training_id) FILTER (WHERE t.status = 'Expired') AS training_expired_count,
    COUNT(DISTINCT o.observation_id) AS observation_count,
    COUNT(DISTINCT e.env_id) FILTER (WHERE e.exceeded = TRUE) AS environmental_exceedance_count
FROM hse.site s
LEFT JOIN hse.incident i ON i.site_id = s.site_id
LEFT JOIN hse.ptw p ON p.site_id = s.site_id AND p.ptw_status = 'OPEN'
LEFT JOIN hse.training t ON t.employee_id IS NOT NULL AND t.expiry_date < CURRENT_DATE
LEFT JOIN hse.observation o ON o.site_id = s.site_id
LEFT JOIN hse.environmental e ON e.site_id = s.site_id AND e.reading_date = CURRENT_DATE
GROUP BY s.site_id, s.site_name;
