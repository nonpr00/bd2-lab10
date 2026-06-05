-- Crear tabla con dos campos tipo cube (uno para búsqueda secuencial, otro indexado):
CREATE EXTENSION IF NOT EXISTS cube;

CREATE TABLE dry_beans (
    id SERIAL PRIMARY KEY,
    features_seq cube,
    features_idx cube
);

--select * from dry_beans;

-- Crear índice GiST sobre features_idx
CREATE INDEX idx_dry_beans_gist
ON dry_beans
USING GIST(features_idx);





-- Duplicamos la data
INSERT INTO dry_beans (features_seq, features_idx)
SELECT features_seq, features_idx FROM dry_beans;

-- Verificar cuántas filas tienes ahora
SELECT count(*) FROM dry_beans;