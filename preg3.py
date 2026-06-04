import psycopg2
import re

conn = psycopg2.connect(
    host="localhost",
    database="dry_beans",
    user="postgres",
    password="linus00_SEO"
)

cur = conn.cursor()

query_vector = """
(
28395,610.291,208.178,143.711,
0.791,1.11,0.998,0.913,
0.001,0.002,0.003,0.004,
0.005,0.006,0.007,0.008
)
"""

ks = [2,4,8,16,32]

print("Resultados de la consulta con el índice KNN de manera secuencial:")


for k in ks:
    sql = f"""
    EXPLAIN ANALYZE
    SELECT *
    FROM dry_beans
    ORDER BY features_seq <-> '{query_vector}'
    LIMIT {k};
    """

    cur.execute(sql)
    plan = "\n".join(r[0] for r in cur.fetchall())
    m = re.search(r'Execution Time: ([0-9.]+)', plan)
    if m:
        print("SEQ", k, m.group(1))

print("\n" + "KNN con indexado usando features_idx:")

for k in ks:
    sql = f"""
    EXPLAIN ANALYZE
    SELECT *
    FROM dry_beans
    ORDER BY features_idx <-> '{query_vector}'
    LIMIT {k};
    """

    cur.execute(sql)
    plan = "\n".join(r[0] for r in cur.fetchall())
    m = re.search(r'Execution Time: ([0-9.]+)', plan)
    if m:
        print("IDX", k, m.group(1))