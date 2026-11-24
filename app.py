# Importamos Streamlit para mostrar la página en el navegador.
import streamlit as st


# Configuramos el nombre que se verá en la pestaña del navegador.
st.set_page_config(page_title="BeneficioFacil")

# Mostramos el nombre y explicamos en qué consiste el proyecto.
st.title("BeneficioFacil")
st.write(
    "BeneficioFacil es un proyecto educativo para ayudarte a descubrir "
    "programas de ayuda del gobierno para medicamentos, alimentos, "
    "atención médica y jubilación."
)
