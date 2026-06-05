# primero
#pip install psycopg2-binary

from ucimlrepo import fetch_ucirepo
import psycopg2

# Dataset
dry_bean = fetch_ucirepo(id=602)
X = dry_bean.data.features

# Conexion
conn = psycopg2.connect(
    host="localhost",
    database="dry_beans",
    #database="tu_bd",
    user="postgres",
    password="linus00_SEO"
)

cur = conn.cursor()

# Insertar datos
for _, row in X.iterrows():
    vector = ",".join(map(str, row.values))
    cube_value = f"({vector})"

    cur.execute("""
        INSERT INTO dry_beans (features_seq, features_idx)
        VALUES (%s::cube, %s::cube)
    """, (cube_value, cube_value))

conn.commit()
cur.close()
conn.close()

print("Datos importados correctamente")