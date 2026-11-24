# Usamos SQLite, que ya viene incluido con Python, para guardar el catálogo.
import sqlite3
from contextlib import closing


# Cada fila contiene el nombre, la categoría, la descripción, el alcance y el enlace oficial.
PROGRAMAS = (
    (
        "Programa de Asistencia Nutricional (PAN)",
        "Alimentación",
        "Ayuda a hogares con ingresos limitados a comprar alimentos elegibles.",
        "Puerto Rico.",
        "https://serviciosenlinea.adsef.pr.gov/programas/programa-asistencia-nutricional-pan",
    ),
    (
        "Ayuda Adicional de Medicare",
        "Medicamentos",
        "Ayuda a personas con ingresos y recursos limitados a pagar los costos "
        "de la cobertura de medicamentos de Medicare (Parte D).",
        "Medicare excluye Puerto Rico, las Islas Vírgenes de EE. UU., Guam, "
        "las Islas Marianas del Norte y Samoa Americana.",
        "https://es.medicare.gov/basics/costs/help/drug-costs",
    ),
    (
        "Beneficios por jubilación del Seguro Social",
        "Jubilación",
        "Ofrece pagos mensuales por jubilación a quienes cumplen los requisitos "
        "de edad y de trabajo cubierto por el Seguro Social.",
        None,
        "https://www.ssa.gov/es/retirement",
    ),
)


def cargar_catalogo():
    # Creamos una base temporal que se borra al cerrar la conexión.
    with closing(sqlite3.connect(":memory:")) as conexion:
        conexion.row_factory = sqlite3.Row
        conexion.execute(
            """
            CREATE TABLE programas (
                nombre TEXT PRIMARY KEY,
                categoria TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                alcance TEXT,
                enlace TEXT NOT NULL
            )
            """
        )

        # Los signos de interrogación indican dónde SQLite coloca los valores de cada fila.
        conexion.executemany(
            "INSERT INTO programas (nombre, categoria, descripcion, alcance, enlace) "
            "VALUES (?, ?, ?, ?, ?)",
            PROGRAMAS,
        )

        # Leemos las filas por categoría para que la pantalla siempre use el mismo orden.
        return conexion.execute(
            "SELECT nombre, categoria, descripcion, alcance, enlace "
            "FROM programas ORDER BY categoria, nombre"
        ).fetchall()
