# Compartimos las opciones de ubicación con el formulario para comparar los mismos valores.
PUERTO_RICO = "Puerto Rico"
ESTADOS_O_DC = "Un estado de EE. UU. o Washington D. C."
UBICACIONES = (
    PUERTO_RICO,
    ESTADOS_O_DC,
    "Otro territorio de EE. UU.",
    "Fuera de EE. UU.",
)


def _comparar_condicion(condicion, coincide, motivo_si, motivo_no, motivo_pendiente):
    # Si falta información, conservamos la condición para revisarla más adelante.
    if coincide is None:
        return {"condicion": condicion, "estado": "por_verificar", "motivo": motivo_pendiente}
    if coincide:
        return {"condicion": condicion, "estado": "coincide", "motivo": motivo_si}
    return {"condicion": condicion, "estado": "no_coincide", "motivo": motivo_no}


def comparar_requisitos(datos):
    # Solo comparamos la residencia cuando el formulario identifica una ubicación conocida.
    ubicacion = datos.get("ubicacion")
    pan = None
    medicare = None
    if ubicacion in UBICACIONES:
        pan = ubicacion == PUERTO_RICO
        medicare = ubicacion == ESTADOS_O_DC

    # La edad indica si se alcanza el mínimo para la jubilación por trabajo propio.
    edad = datos.get("edad")
    edad_jubilacion = None if edad is None else edad >= 62

    # Guardamos por programa la fuente oficial y el motivo de cada resultado.
    return {
        "Programa de Asistencia Nutricional (PAN)": {
            "fuente": "https://serviciosenlinea.adsef.pr.gov/programas/programa-asistencia-nutricional-pan",
            "condiciones": [
                _comparar_condicion(
                    "Residencia en Puerto Rico",
                    pan,
                    "La ubicación indicada es Puerto Rico.",
                    "La ubicación indicada está fuera de Puerto Rico.",
                    "Falta confirmar la ubicación.",
                ),
                {
                    "condicion": "Ingresos y recursos del hogar",
                    "estado": "por_verificar",
                    "motivo": "Faltan los ingresos, los recursos y el número de personas del hogar.",
                },
            ],
        },
        "Ayuda Adicional de Medicare": {
            "fuente": "https://secure.ssa.gov/apps10/poms.nsf/lnx/0603001020",
            "condiciones": [
                _comparar_condicion(
                    "Residencia en uno de los 50 estados o Washington D. C.",
                    medicare,
                    "La ubicación indicada está en uno de los 50 estados o Washington D. C.",
                    "La ubicación indicada está fuera de los 50 estados y Washington D. C.",
                    "Falta confirmar la ubicación.",
                ),
                {
                    "condicion": "Ingresos y recursos",
                    "estado": "por_verificar",
                    "motivo": "Faltan las cifras de ingresos y recursos que requiere el programa.",
                },
                {
                    "condicion": "Derecho a Medicare Parte A o Parte B",
                    "estado": "por_verificar",
                    "motivo": "Falta confirmar el derecho a Medicare Parte A o Parte B.",
                },
            ],
        },
        "Beneficios por jubilación del Seguro Social": {
            "fuente": "https://www.ssa.gov/es/retirement/eligibility",
            "condiciones": [
                _comparar_condicion(
                    "Edad mínima de 62 años para jubilación por trabajo propio",
                    edad_jubilacion,
                    "La edad indicada es de 62 años o más.",
                    "La edad indicada es menor de 62 años.",
                    "Falta confirmar la edad.",
                ),
                {
                    "condicion": "Historial de trabajo cubierto por el Seguro Social",
                    "estado": "por_verificar",
                    "motivo": "Falta comprobar el historial laboral con el Seguro Social.",
                },
            ],
        },
    }
