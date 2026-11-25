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

## Tarea 4. Comparación con los requisitos — completada

**Plan de trabajo.** Revisar las fuentes oficiales de los tres programas del catálogo y documentar qué requisitos se pueden comprobar con el formulario. Crear `requisitos.py` con una función que reciba los datos de búsqueda y devuelva, para cada programa, las condiciones que coinciden, las que no coinciden y las que quedan por verificar, junto con el motivo y la fuente oficial. Conectar la función en `app.py` después de un envío válido. Usar la ubicación para evaluar el alcance del PAN y de la Ayuda Adicional de Medicare cuando la opción seleccionada permita hacerlo, y usar la edad para revisar el requisito de jubilación que respalde la fuente oficial. Dejar por verificar los ingresos, los recursos, la cobertura de Medicare y el historial laboral cuando corresponda. Añadir en `app.py` una tabla de solo lectura por programa debajo del formulario, con la condición, el estado, el motivo y un enlace a la fuente oficial. Así se pueden verificar las comparaciones desde el navegador. Organizar `app.py` en dos pestañas de Streamlit, con el catálogo en la primera y la búsqueda y comparación en la segunda. El título y la introducción serán comunes.

**Plan de pruebas.**


1. x**Abre la app.** Si ya está abierta, recarga la página. Si está apagada, abre una terminal en `BeneficioFacil`, ejecuta `source .venv/bin/activate` y luego `python -m streamlit run app.py`. Abre la dirección que aparece junto a `Local URL`. Haz las demás pruebas en el navegador.
2. x**Revisa el catálogo.** Comprueba que **Catálogo de beneficios** sea la primera pestaña y que esté seleccionada al abrir la app. Busca las tres fichas del PAN, la Ayuda Adicional de Medicare y la jubilación del Seguro Social. Abre los enlaces de las tres fichas y comprueba que llevan a las páginas oficiales.
3. x**Prueba el formulario vacío.** Abre **Buscar beneficios** y pulsa el botón **Buscar beneficios** antes de llenar los campos. Deben aparecer mensajes para la edad, la ubicación y la situación económica. La sección **Comparación de requisitos** debe seguir oculta.
4. x**Busca con 62 años en Puerto Rico.** Escribe `62`, elige **Puerto Rico** y **Prefiero no responder**. Pulsa **Buscar beneficios**. Debe aparecer «Datos de búsqueda recibidos» y, debajo del formulario, una tabla por programa con **Condición**, **Estado** y **Motivo**. La residencia debe decir **Coincide** para el PAN y **No coincide** para Medicare. La edad para jubilación debe decir **Coincide**.
5. x**Revisa las tablas.** Intenta editar una celda. Su contenido debe permanecer igual. Comprueba que los ingresos y recursos del PAN y de Medicare, el derecho a Medicare Parte A o Parte B y el historial laboral para jubilación digan **Por verificar**. Abre el enlace a los requisitos oficiales que aparece debajo de cada tabla.
6. x**Cambia de ubicación.** Conserva la edad en `62`, elige **Un estado de EE. UU. o Washington D. C.** y vuelve a buscar. La residencia del PAN debe decir **No coincide** y la de Medicare, **Coincide**. Repite con **Otro territorio de EE. UU.** y con **Fuera de EE. UU.**. En ambos casos, las dos condiciones de residencia deben decir **No coincide**.
7. x**Cambia la edad y la situación económica.** Busca con `61`, `62` y `63` años. Pulsa **Buscar beneficios** después de cada cambio. La edad para jubilación debe decir **No coincide** a los 61 y **Coincide** a los 62 y 63. Luego prueba **Me cuesta cubrir gastos básicos** y **Me alcanza para cubrir gastos básicos**, enviando el formulario cada vez. Los ingresos y recursos deben seguir como **Por verificar**.
8. x**Cambia de pestaña con una comparación visible.** Abre **Catálogo de beneficios** y vuelve a **Buscar beneficios** sin recargar la página. Debes ver la misma comparación.
9. x**Prueba edades inválidas.** Después de una búsqueda válida, escribe `-1` y pulsa **Buscar beneficios**. Debe aparecer «La edad debe ser un número entero igual o mayor que cero» y las tablas anteriores deben desaparecer. Repite con `62.5` y comprueba que aparece el mismo error. Vuelve al catálogo y confirma que siguen las tres fichas.
10. x**Prueba con una ventana estrecha.** Reduce el ancho del navegador. Abre las dos pestañas y haz otra búsqueda válida. Comprueba que puedes usar el formulario, leer las tres columnas de cada tabla y abrir los enlaces.

**Cambios realizados.** Se creó `requisitos.py` y se conectó la comparación al formulario de `app.py`. Cada condición devuelve un estado y un motivo, y cada programa incluye su fuente oficial. La comparación se guarda en la sesión tras un envío válido y se borra tras uno inválido. Para Ayuda Adicional se pudo evaluar todas las opciones actuales de ubicación porque su regla exige residir en uno de los 50 estados o Washington D. C. Los datos de ubicación ausentes o sin reconocer quedan por verificar.

**Resultados de pruebas.** Pasó `py_compile`. Se contrastaron las reglas con [ADSEF](https://serviciosenlinea.adsef.pr.gov/programas/programa-asistencia-nutricional-pan), [Medicare](https://es.medicare.gov/basics/costs/help/drug-costs), el [manual de Ayuda Adicional del Seguro Social](https://secure.ssa.gov/apps10/poms.nsf/lnx/0603001020) y los [requisitos de jubilación del Seguro Social](https://www.ssa.gov/es/retirement/eligibility). El primer ensayo automatizado falló porque asignaba los nombres de los programas según un orden distinto al del catálogo. Se corrigió el ensayo para identificarlos por categoría. Pasaron los casos de ubicación, edades de 61, 62 y 63, edad ausente y requisitos pendientes. `AppTest` confirmó las tres opciones económicas, la conservación del catálogo y que un envío inválido limpia la comparación anterior.

El 25 de noviembre de 2026 se volvió a comprobar la sintaxis de los tres archivos Python. Pasaron 20 combinaciones de edad y ubicación. AppTest confirmó que aparecen las tres fichas, que un envío válido guarda la comparación y que un envío con edad negativa la borra. La prueba manual en el navegador quedó pendiente.

El 25 de noviembre de 2026, a petición del usuario, se añadieron en `app.py` tres tablas de solo lectura con `st.table`. Cada tabla muestra la condición, su estado y el motivo, y debajo incluye el enlace a los requisitos oficiales.

`AppTest` verificó las siete filas y los tres enlaces, las búsquedas con 61, 62 y 63 años, las dos ubicaciones de las pruebas y el estado pendiente de ingresos y recursos. Un envío inválido ocultó las tablas y conservó el catálogo. El primer ensayo excedió el límite de tres segundos. El reintento pasó al precargar Pandas y PyArrow en el ensayo y usar un límite de diez segundos.

Se organizó `app.py` con `st.tabs`. **Buscar beneficios** contiene el formulario y las tablas de solo lectura. **Catálogo de beneficios** contiene las tres fichas. El título y la introducción se muestran sobre las pestañas.

Pasaron la comprobación de sintaxis y `AppTest`. La prueba confirmó el orden de las pestañas, las tres fichas y sus enlaces en el catálogo, y las tablas en la pestaña de búsqueda tras un envío válido. También confirmó que la comparación permanece al volver a ejecutar la app durante la sesión y se borra tras un envío inválido. El primer ensayo contó las descripciones como enlaces. Al contar únicamente los enlaces oficiales, pasó.

Por solicitud del usuario, **Catálogo de beneficios** pasó a ser la primera pestaña. `AppTest` confirmó el nuevo orden, las tres fichas del catálogo y las tres tablas tras una búsqueda válida.

El 25 de noviembre de 2026, el usuario confirmó que las pruebas manuales en el navegador pasaron y solicitó las instrucciones para registrar la tarea en Git.

**Pendientes.** Ninguno para esta tarea.

--------------------------------------------------

## Tarea 5. Presentación de resultados — completada

**Plan de trabajo.** Añadir un resumen de posibles beneficios en **Buscar beneficios**, entre el formulario y las tablas de comparación. Usar los estados que ya devuelve `requisitos.py`. Incluir un programa si ninguna condición evaluada figura como «No coincide». En cada resultado, mostrar el nombre del programa, las condiciones pendientes, los documentos que indique la agencia y un enlace oficial para continuar. Explicar que la agencia confirma la elegibilidad. Si ninguna opción aparece, mostrar un mensaje que indique que la búsqueda no encontró posibles beneficios con esos datos. Consultar las fuentes oficiales de los tres programas antes de añadir en `catalogo.py` las indicaciones sobre documentos. Si la lista depende del caso o la agencia no publica una lista, indicarlo y enlazar sus instrucciones. Leer esos datos del catálogo en `app.py` y usar la comparación guardada para actualizar el resumen tras cada envío.

**Plan de pruebas.**

1. xAbre la app. Revisa que el catálogo siga en la primera pestaña con sus tres fichas. Abre **Buscar beneficios**. El resumen debe aparecer al enviar una búsqueda válida.
2. xBusca con **62 años**, **Puerto Rico** y **Prefiero no responder**. El resumen debe mostrar el PAN y la jubilación del Seguro Social. Debajo deben aparecer las tablas de comparación.
3. xBusca con **61 años** y **Un estado de EE. UU. o Washington D. C.**. El resumen debe mostrar solo la Ayuda Adicional de Medicare. Luego cambia la ubicación a **Otro territorio de EE. UU.** y vuelve a buscar. Debe aparecer el mensaje de búsqueda sin posibles beneficios.
4. xRevisa las condiciones pendientes y los documentos que aparecen en cada resultado. Abre el enlace oficial y comprueba que la agencia respalda la información publicada en la app.
5. xDespués de una búsqueda válida, escribe `-1` y vuelve a buscar. Debe aparecer el mensaje de edad inválida y deben desaparecer el resumen y las tablas anteriores.
6. xReduce el ancho de la ventana y repite una búsqueda válida. Comprueba que puedes leer los resultados y abrir los enlaces. Cambia al catálogo y vuelve a la búsqueda para comprobar que el resumen sigue visible.
7. Ejecutar una prueba automatizada con `AppTest` para verificar los casos con varios resultados, un resultado, sin resultados y el borrado tras un envío inválido.

**Cambios realizados.** El usuario aprobó el plan el 25 de noviembre de 2026. `app.py` muestra los posibles beneficios encima de las tablas, con los requisitos pendientes y la guía de documentos de cada programa. `catalogo.py` guarda las indicaciones y enlaces de [ADSEF para el PAN](https://serviciosenlinea.adsef.pr.gov/programas/programa-asistencia-nutricional-pan), [Seguro Social para Ayuda Adicional](https://www.ssa.gov/medicare/part-d-extra-help) y [Seguro Social para jubilación](https://www.ssa.gov/espanol/beneficios/jubilacion/planificador/solicitar5.html).

**Resultados de pruebas.** Pasaron la comprobación de sintaxis y `git diff --check`. `AppTest` confirmó que el catálogo aparece primero, que el resumen muestra dos, uno o cero programas según los datos de las pruebas 2 y 3, que los requisitos pendientes y los enlaces aparecen en cada resultado, y que un envío inválido limpia el resumen y las tablas.

El 25 de noviembre de 2026, el usuario confirmó que las pruebas manuales de la tarea 5 pasaron en el navegador y solicitó las instrucciones para registrar la tarea en Git.

**Pendientes.** Ninguno para esta tarea.
