# Importamos Streamlit para mostrar la página en el navegador.
import streamlit as st

# Importamos la función que lee los programas del catálogo.
from catalogo import cargar_catalogo


# Configuramos el nombre que se verá en la pestaña del navegador.
st.set_page_config(page_title="BeneficioFacil")

# Mostramos el nombre y explicamos en qué consiste el proyecto.
st.title("BeneficioFacil")
st.write(
    "BeneficioFacil es un proyecto educativo para ayudarte a descubrir "
    "programas de ayuda del gobierno para medicamentos, alimentos, "
    "atención médica y jubilación."
)

# Agrupamos los campos para revisar sus valores cuando se pulse el botón.
st.header("Formulario de búsqueda")
with st.form("busqueda_beneficios"):
    edad_ingresada = st.text_input("Edad en años cumplidos")
    ubicacion = st.selectbox(
        "Ubicación",
        [
            "Puerto Rico",
            "Un estado de EE. UU. o Washington D. C.",
            "Otro territorio de EE. UU.",
            "Fuera de EE. UU.",
        ],
        index=None,
        placeholder="Selecciona tu ubicación",
    )
    situacion_economica = st.selectbox(
        "Situación económica general",
        [
            "Me alcanza para cubrir gastos básicos",
            "Me cuesta cubrir gastos básicos",
            "Prefiero no responder",
        ],
        index=None,
        placeholder="Selecciona una opción",
    )
    buscar = st.form_submit_button("Buscar beneficios")

# Revisamos cada campo y mostramos juntos los mensajes que correspondan.
if buscar:
    errores = []
    edad_texto = edad_ingresada.strip()
    edad = None
    if edad_texto.isdecimal():
        try:
            edad = int(edad_texto)
        except ValueError:
            # Python puede rechazar números con demasiados dígitos.
            pass
    if not edad_texto:
        errores.append("Escribe tu edad en años cumplidos.")
    elif edad is None:
        errores.append("La edad debe ser un número entero igual o mayor que cero.")
    if ubicacion is None:
        errores.append("Selecciona tu ubicación.")
    if situacion_economica is None:
        errores.append("Selecciona una opción de situación económica.")

    # Guardamos únicamente el último envío válido en la sesión de Streamlit.
    if errores:
        st.session_state.pop("datos_busqueda", None)
        for error in errores:
            st.error(error)
    else:
        st.session_state.datos_busqueda = {
            "edad": edad,
            "ubicacion": ubicacion,
            "situacion_economica": situacion_economica,
        }
        st.success("Datos de búsqueda recibidos.")

# Mostramos cada programa con su descripción y un enlace a la agencia responsable.
st.header("Catálogo de beneficios")
for programa in cargar_catalogo():
    st.subheader(programa["nombre"])
    st.caption(programa["categoria"])
    st.write(programa["descripcion"])
    if programa["alcance"]:
        st.write(f"Alcance: {programa['alcance']}")
    st.markdown(f"[Consultar fuente oficial de {programa['nombre']}]({programa['enlace']})")
