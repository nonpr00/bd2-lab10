import psycopg2
import re
import pandas as pd
import matplotlib.pyplot as plt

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

ks = [2, 4, 8, 16, 32]

seq_times = []
idx_times = []

print("Búsqueda secuencial")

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
        time = float(m.group(1))
        seq_times.append(time)
        print(f"k={k}: {time:.3f} ms")

print("\nBúsqueda con índice GiST")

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
        time = float(m.group(1))
        idx_times.append(time)
        print(f"k={k}: {time:.3f} ms")

# TABLA DE RESULTADOS
df = pd.DataFrame({
    "k": ks,
    "Sin_Indice_ms": seq_times,
    "Con_Indice_GiST_ms": idx_times
})

print("\nTabla de resultados:")
print(df)

# Guardamos tabla en CSV
df.to_csv("resultados_knn.csv", index=False)

# Grafico
plt.figure(figsize=(8, 5))
plt.plot(ks, seq_times, marker='o', label='Sin índice')
plt.plot(ks, idx_times, marker='s', label='Con índice GiST')

plt.title("KNN en PostgreSQL: Tiempo de ejecución")
plt.xlabel("k")
plt.ylabel("Tiempo (ms)")
plt.xticks(ks)
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig("comparacion_knn.png", dpi=300)
plt.show()

cur.close()
conn.close()