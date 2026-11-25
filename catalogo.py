# Usamos SQLite, que ya viene incluido con Python, para guardar el catálogo.
import sqlite3
from contextlib import closing


# Cada fila reúne la ficha del programa y la guía oficial sobre sus documentos.
PROGRAMAS = (
    (
        "Programa de Asistencia Nutricional (PAN)",
        "Alimentación",
        "Ayuda a hogares con ingresos limitados a comprar alimentos elegibles.",
        "Puerto Rico.",
        "https://serviciosenlinea.adsef.pr.gov/programas/programa-asistencia-nutricional-pan",
        "Según tu caso, ADSEF puede pedir identificación con foto, prueba de domicilio "
        "y comprobantes de ingresos y recursos. Consulta la lista completa.",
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
        "Para preparar la solicitud, el Seguro Social recomienda reunir estados bancarios, "
        "declaraciones de impuestos y datos de cuentas de retiro y pensiones. "
        "Incluye los de tu cónyuge si corresponde.",
        "https://www.ssa.gov/medicare/part-d-extra-help",
    ),
    (
        "Beneficios por jubilación del Seguro Social",
        "Jubilación",
        "Ofrece pagos mensuales por jubilación a quienes cumplen los requisitos "
        "de edad y de trabajo cubierto por el Seguro Social.",
        None,
        "https://www.ssa.gov/es/retirement",
        "Según tu caso, el Seguro Social puede pedir una prueba de edad, un registro de tu "
        "número de Seguro Social y el W-2 o la declaración de trabajo por cuenta propia "
        "del año anterior. Consulta la lista completa.",
        "https://www.ssa.gov/espanol/beneficios/jubilacion/planificador/solicitar5.html",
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
                enlace TEXT NOT NULL,
                documentos TEXT NOT NULL,
                enlace_documentos TEXT NOT NULL
            )
            """
        )

        # Los signos de interrogación indican dónde SQLite coloca los valores de cada fila.
        conexion.executemany(
            "INSERT INTO programas "
            "(nombre, categoria, descripcion, alcance, enlace, documentos, enlace_documentos) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            PROGRAMAS,
        )

        # Leemos las filas por categoría para que la pantalla siempre use el mismo orden.
        return conexion.execute(
            "SELECT nombre, categoria, descripcion, alcance, enlace, documentos, enlace_documentos "
            "FROM programas ORDER BY categoria, nombre"
        ).fetchall()
