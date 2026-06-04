CREATE EXTENSION IF NOT EXISTS cube;

CREATE TABLE dry_beans (
    id SERIAL PRIMARY KEY,
    features_seq cube,
    features_idx cube
);

--select * from dry_beans;

CREATE INDEX idx_dry_beans_gist
ON dry_beans
USING GIST(features_idx);