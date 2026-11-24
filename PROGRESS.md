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

## Tarea 2. Catálogo de beneficios — completada

**Plan de trabajo.** Crear `catalogo.py` con un catálogo inicial en SQLite usando el módulo `sqlite3` de Python. Proponer tres programas de áreas como alimentación, medicamentos y jubilación. Verificar cada uno en la página de la agencia responsable y guardar su nombre, categoría, descripción breve en español y enlace oficial. Indicar el alcance geográfico si la fuente lo aclara. En `app.py`, mostrar los programas y sus enlaces debajo de la pantalla inicial. Usar una base en memoria para este catálogo inicial.

**Plan de pruebas.**

1. Comprobar la sintaxis de `catalogo.py` y `app.py`.
2. Cargar el catálogo dos veces y verificar que ambas lecturas devuelven los mismos tres programas, sin duplicados, con los campos requeridos.
3. Abrir cada fuente oficial y comprobar que respalda el nombre, la descripción y cualquier alcance geográfico indicado.
4. Ejecutar la app y comprobar que se conserva el encabezado inicial y aparecen los tres programas con enlaces que se pueden abrir.

**Cambios realizados.** El usuario aprobó el plan el 24 de noviembre de 2026. Se creó `catalogo.py` para cargar en SQLite en memoria el PAN de Puerto Rico, la Ayuda Adicional de Medicare y los beneficios por jubilación del Seguro Social. `app.py` muestra las fichas y sus enlaces oficiales debajo de la introducción. La ficha de Medicare muestra los territorios excluidos, incluido Puerto Rico. La fuente de jubilación consultada describe el beneficio sin delimitar su alcance geográfico, por lo que se dejó ese campo vacío.

**Resultados de pruebas.** Pasó la comprobación de sintaxis de ambos archivos con `py_compile`. Dos lecturas de SQLite devolvieron los mismos tres programas sin duplicados y con los campos obligatorios. Se abrieron y contrastaron las fuentes oficiales de [ADSEF](https://serviciosenlinea.adsef.pr.gov/programas/programa-asistencia-nutricional-pan), [Medicare](https://es.medicare.gov/basics/costs/help/drug-costs) y la [Administración del Seguro Social](https://www.ssa.gov/es/retirement). La prueba automatizada de Streamlit (`AppTest`) confirmó el título y la introducción, las tres fichas con sus categorías y descripciones, los alcances registrados y los tres enlaces, sin excepciones de la app. El 24 de noviembre de 2026, el usuario confirmó que pasó la prueba manual en el navegador y pidió los comandos para el commit.

**Pendientes.** Ninguno para esta tarea.

--------------------------------------------------

## Tarea 3. Formulario de búsqueda — completada

**Plan de trabajo.** Añadir en `app.py` un formulario de Streamlit debajo del catálogo. Pedir la edad en años cumplidos como número entero igual o mayor que cero, la ubicación (Puerto Rico, un estado de EE. UU. o Washington D. C., otro territorio de EE. UU., o fuera de EE. UU.) y la situación económica general (me alcanza para cubrir gastos básicos, me cuesta cubrirlos, o prefiero no responder). Dejar los campos sin selección inicial. Al pulsar «Buscar beneficios», señalar los campos incompletos o inválidos y confirmar en pantalla cuando los datos sean válidos. Los datos se usarán en la sesión y la comparación con los requisitos se hará en la tarea 4.

**Plan de pruebas.**

1. Comprobar la sintaxis de `app.py` y verificar con `AppTest` que se mantienen el encabezado y las tres fichas del catálogo.
2. Enviar el formulario con una edad entera válida, una ubicación y una situación económica. Verificar que aparece la confirmación, también al elegir «Prefiero no responder».
3. Enviar el formulario vacío y luego con un solo campo sin completar. Verificar que el mensaje identifica cada campo pendiente. Comprobar que se aceptan cero años y que se rechazan edades negativas o decimales.
4. Abrir la app en el navegador y comprobar que se puede completar y enviar el formulario en una ventana estrecha.

**Cambios realizados.** El usuario aprobó el plan el 24 de noviembre de 2026. Se añadió el formulario en `app.py`. A petición del usuario, se movió justo antes del encabezado del catálogo. La edad se pide en un campo de texto para que la app pueda explicar por qué una entrada negativa o decimal es inválida. Las dos listas empiezan sin selección. La app guarda los datos válidos en la sesión de Streamlit y elimina los datos del envío anterior si se vuelve a enviar el formulario con errores.

**Resultados de pruebas.** Pasó `py_compile`. `AppTest` verificó el título, las tres fichas, los campos inicialmente vacíos, los envíos válidos (incluidos cero años y «Prefiero no responder»), los mensajes para cada campo vacío y el rechazo de edades negativas, decimales, con letras o con demasiados dígitos. También confirmó que un envío inválido elimina los datos guardados del envío anterior. Tras mover el formulario, otra prueba con `AppTest` confirmó el orden de los encabezados, la presencia de las tres fichas y el envío válido. El 24 de noviembre de 2026, el usuario confirmó que realizó las pruebas manuales de la tarea y que el formulario funciona correctamente.

**Pendientes.** Ninguno para esta tarea.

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
