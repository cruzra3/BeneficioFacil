# Importamos Streamlit para mostrar la página en el navegador.
import streamlit as st

# Importamos el catálogo y las reglas que se aplican a los datos del formulario.
from catalogo import cargar_catalogo
from requisitos import UBICACIONES, comparar_requisitos


# Configuramos el nombre que se verá en la pestaña del navegador.
st.set_page_config(page_title="BeneficioFacil")

# Mostramos el nombre y explicamos en qué consiste el proyecto.
st.title("BeneficioFacil")
st.write(
    "BeneficioFacil es un proyecto educativo para ayudarte a descubrir "
    "programas de ayuda del gobierno para medicamentos, alimentos, "
    "atención médica y jubilación."
)

# Ponemos el catálogo primero para mostrarlo al abrir la aplicación.
pestana_catalogo, pestana_busqueda = st.tabs(["Catálogo de beneficios", "Buscar beneficios"])

# Leemos el catálogo una vez para usar sus fichas en ambas pestañas.
programas = cargar_catalogo()

with pestana_busqueda:
    # Agrupamos los campos para revisar sus valores cuando se pulse el botón.
    st.header("Formulario de búsqueda")
    with st.form("busqueda_beneficios"):
        edad_ingresada = st.text_input("Edad en años cumplidos")
        ubicacion = st.selectbox(
            "Ubicación",
            UBICACIONES,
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

        # Guardamos los datos y la comparación del envío válido en la sesión de Streamlit.
        if errores:
            st.session_state.pop("datos_busqueda", None)
            st.session_state.pop("comparacion_requisitos", None)
            for error in errores:
                st.error(error)
        else:
            datos_busqueda = {
                "edad": edad,
                "ubicacion": ubicacion,
                "situacion_economica": situacion_economica,
            }
            st.session_state.comparacion_requisitos = comparar_requisitos(datos_busqueda)
            st.session_state.datos_busqueda = datos_busqueda
            st.success("Datos de búsqueda recibidos.")

    # Usamos la última comparación válida para elegir los posibles beneficios.
    comparacion = st.session_state.get("comparacion_requisitos")
    if comparacion:
        st.header("Posibles beneficios")
        posibles = []
        for programa in programas:
            condiciones = comparacion[programa["nombre"]]["condiciones"]
            if all(condicion["estado"] != "no_coincide" for condicion in condiciones):
                posibles.append((programa, condiciones))

        # Explicamos qué falta revisar y enlazamos la guía de cada agencia.
        if posibles:
            st.write("La agencia de cada programa confirma si cumples los requisitos.")
            for programa, condiciones in posibles:
                st.subheader(programa["nombre"])
                for condicion in condiciones:
                    if condicion["estado"] == "por_verificar":
                        st.markdown(f"- **Por verificar.** {condicion['condicion']}")
                st.write(programa["documentos"])
                st.markdown(f"[Consultar la guía oficial de documentos]({programa['enlace_documentos']})")
        else:
            st.info("La búsqueda no encontró posibles beneficios con estos datos.")

        # Mostramos las condiciones de todos los programas en tablas de solo lectura.
        st.header("Comparación de requisitos")
        nombres_estados = {
            "coincide": "Coincide",
            "no_coincide": "No coincide",
            "por_verificar": "Por verificar",
        }
        for nombre, resultado in comparacion.items():
            st.subheader(nombre)

            # Cada condición del programa se convierte en una fila de la tabla.
            filas = [
                {
                    "Condición": condicion["condicion"],
                    "Estado": nombres_estados[condicion["estado"]],
                    "Motivo": condicion["motivo"],
                }
                for condicion in resultado["condiciones"]
            ]
            st.table(filas)
            st.markdown(f"[Consultar requisitos oficiales de {nombre}]({resultado['fuente']})")

with pestana_catalogo:
    # Mostramos cada programa con su descripción y un enlace a la agencia responsable.
    st.header("Catálogo de beneficios")
    for programa in programas:
        st.subheader(programa["nombre"])
        st.caption(programa["categoria"])
        st.write(programa["descripcion"])
        if programa["alcance"]:
            st.write(f"Alcance: {programa['alcance']}")
        st.markdown(f"[Consultar fuente oficial de {programa['nombre']}]({programa['enlace']})")
