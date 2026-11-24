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

# Mostramos cada programa con su descripción y un enlace a la agencia responsable.
st.header("Catálogo de beneficios")
for programa in cargar_catalogo():
    st.subheader(programa["nombre"])
    st.caption(programa["categoria"])
    st.write(programa["descripcion"])
    if programa["alcance"]:
        st.write(f"Alcance: {programa['alcance']}")
    st.markdown(f"[Consultar fuente oficial de {programa['nombre']}]({programa['enlace']})")
