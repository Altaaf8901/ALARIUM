BEGIN;

INSERT INTO schema_versions (version, description)
VALUES (2, 'forecast resolution reporting foundation')
ON CONFLICT (version) DO NOTHING;

CREATE TABLE IF NOT EXISTS forecast_resolutions (
    resolution_id TEXT PRIMARY KEY,
    forecast_id TEXT NOT NULL UNIQUE REFERENCES forecasts(forecast_id),
    observed_outcome INTEGER NOT NULL CHECK (observed_outcome IN (0, 1)),
    resolved_at TIMESTAMPTZ NOT NULL,
    inserted_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE OR REPLACE TRIGGER forecast_resolutions_reject_mutation
BEFORE UPDATE OR DELETE OR TRUNCATE ON forecast_resolutions
FOR EACH STATEMENT
EXECUTE FUNCTION reject_append_only_mutation();

CREATE OR REPLACE TRIGGER forecast_resolutions_audit_insert
AFTER INSERT ON forecast_resolutions
FOR EACH ROW
EXECUTE FUNCTION record_ledger_insert('resolution_id');

COMMIT;
