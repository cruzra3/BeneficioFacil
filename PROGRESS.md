# Progreso de BeneficioFacil

Los cinco bloques recogen una propuesta de plan. Cada tarea requiere aprobación antes de implementarse.

## Tarea 1. Pantalla inicial de Streamlit — completada

**Plan de trabajo.** Crear `app.py` con una pantalla en español que explique para qué sirve BeneficioFacil. Declarar Streamlit en `requirements.txt` y documentar en `README.md` cómo instalarlo y abrir la app.

**Plan de pruebas.** Comprobar la sintaxis de `app.py` y ejecutar la aplicación con Streamlit. Confirmar que abre sin errores y muestra el nombre y la descripción en español. Revisar que el texto sea legible en una ventana estrecha.
Pruebas previstas
1. Ejecutar python -m py_compile app.py y comprobar que termina sin errores de sintaxis.
2. Ejecutar python -m streamlit run app.py, abrir la dirección que indique la terminal y comprobar que aparecen el nombre y la descripción en español.
3. Estrechar la ventana del navegador y comprobar que el texto se mantiene legible y no se corta.



**Cambios realizados.** Se implementó la pantalla inicial en `app.py`, se declaró Streamlit en `requirements.txt` y se añadieron los pasos de instalación y arranque en `README.md`.

**Resultados de pruebas.** `python -m py_compile app.py` pasó con Python 3.14.7. La instalación inicial desde el entorno restringido falló. Durante el reintento, se comprobó que Streamlit 1.67.0 ya estaba instalado en `.venv` y que `python -m pip check` no encontró dependencias rotas. Se canceló la descarga duplicada. La prueba de Streamlit confirmó el título y la descripción sin excepciones. El servidor local arrancó y Chrome mostró el título y el párrafo completo en una ventana de escritorio. El usuario confirmó que la pantalla funciona en el tamaño normal y en una ventana estrecha.

**Pendientes.** Ninguno para esta tarea. El usuario confirmó las pruebas manuales y solicitó los comandos para registrar el avance en Git.

--------------------------------------------------

## Tarea 2. Catálogo de beneficios — pendiente

**Plan de trabajo.** Organizar en SQLite un catálogo inicial a partir de fuentes oficiales. Registrar la fuente de cada programa.

**Plan de pruebas.** Comprobar que la app puede leer el catálogo y que cada programa muestra su enlace oficial.

**Cambios realizados.** Ninguno.

**Resultados de pruebas.** Pendientes.

**Pendientes.** Definir los programas iniciales al preparar esta tarea.

--------------------------------------------------

## Tarea 3. Formulario de búsqueda — pendiente

**Plan de trabajo.** Añadir un formulario para indicar edad, ubicación y situación económica general.

**Plan de pruebas.** Comprobar que el formulario acepta datos válidos y muestra mensajes claros si faltan datos requeridos o algún valor es inválido.

**Cambios realizados.** Ninguno.

**Resultados de pruebas.** Pendientes.

**Pendientes.** Definir los campos y sus opciones al preparar esta tarea.

--------------------------------------------------

## Tarea 4. Comparación con los requisitos — pendiente

**Plan de trabajo.** Comparar los datos del formulario con los requisitos publicados y distinguir qué condiciones quedan por verificar.

**Plan de pruebas.** Ejecutar casos con requisitos que coinciden, requisitos que no coinciden y datos insuficientes. Confirmar el resultado esperado en cada caso.

**Cambios realizados.** Ninguno.

**Resultados de pruebas.** Pendientes.

**Pendientes.** Definir las reglas a partir del catálogo inicial.

--------------------------------------------------

## Tarea 5. Presentación de resultados — pendiente

**Plan de trabajo.** Mostrar los posibles beneficios, sus enlaces oficiales, los documentos necesarios y los requisitos pendientes de verificar.

**Plan de pruebas.** Completar la búsqueda de principio a fin y revisar casos con y sin resultados en una ventana ancha y en una estrecha.

**Cambios realizados.** Ninguno.

**Resultados de pruebas.** Pendientes.

**Pendientes.** Definir el formato final de los resultados.
