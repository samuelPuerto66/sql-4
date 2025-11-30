import pandas as pd
import psycopg2


conn = psycopg2.connect(
dbname="escuela_psql",
user="usuario",
password="contraseña",
host="localhost"
)
# Ejecutar consulta SQL
query = """
SELECT e.edad, c.creditos, m.calificacion
FROM estudiantes e
JOIN matriculas m ON e.id = m.estudiante_id
JOIN cursos c ON m.curso_codigo = c.codigo
"""
# Cargar en DataFrame de pandas
df = pd.read_sql(query, conn)