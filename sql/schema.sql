CREATE TABLE IF NOT EXISTS integration_events (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    service TEXT NOT NULL CHECK (length(service) >= 1),
    endpoint TEXT NOT NULL CHECK (length(endpoint) >= 1),
    status_code INTEGER NOT NULL CHECK (status_code BETWEEN 100 AND 599),
    response_time_ms DOUBLE PRECISION NOT NULL CHECK (response_time_ms >= 0),
    success BOOLEAN NOT NULL,
    retry_count INTEGER NOT NULL CHECK (retry_count >= 0),
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);