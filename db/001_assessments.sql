CREATE TABLE IF NOT EXISTS assessments_v3 (
 id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 owner text NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now(),
 score double precision NOT NULL CHECK(score BETWEEN 0 AND 100),
 probabilities jsonb NOT NULL,
 consent_version text NOT NULL
);
CREATE INDEX IF NOT EXISTS assessments_v3_owner_idx ON assessments_v3(owner,created_at DESC);
