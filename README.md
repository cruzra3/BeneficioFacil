# Protocolo sencillo para aprender a desarrollar con IA

Guía práctica para construir aplicaciones por etapas con ChatGPT, Codex, Python y
Streamlit. No es un estándar oficial de OpenAI.

El proyecto de ejemplo se llama **`BeneficioFacil`**: una aplicación web que ayuda
a Descubrir ayudas y beneficios gubernamentales.  Muchas personas desconocen programas 
de asistencia para medicamentos, alimentación, servicios médicos y jubilación.  Su alcance, 
sus límites y sus cinco tareas están definidos en `AGENTS.md`.

## 1. Archivos del proyecto

| Archivo | Función |
| --- | --- |
| `README.md` | Explica cómo empezar, colaborar con la IA y usar Git. |
| `AGENTS.md` | Reúne las reglas del asistente, los requisitos y el plan de cinco tareas. |
| `PROGRESS.md` | Registra los planes, cambios y resultados de cada tarea. Comienza vacío. |
| `.gitignore` | Excluye secretos, entornos, cachés y datos locales del control de versiones. |

Los **dos primeros archivos** son la guía y la especificación. Los otros 
son archivos de apoyo: conserva `PROGRESS.md` aunque esté vacío y revisa o
crea `.gitignore` antes del primer commit. La guía y las reglas contienen
también el prompt maestro y el plan del proyecto.

Al reutilizar la plantilla para otra aplicación, cambia el nombre, objetivo,
funciones y plan en `AGENTS.md`; adapta este documento únicamente si
cambia el procedimiento de trabajo. No copies la carpeta oculta `.git` de otro
proyecto.

## 2. Empezar una sesión con ChatGPT o Codex

1. Abre la carpeta correcta y permite al asistente acceder únicamente a los
   archivos necesarios.
2. Pídele que lea `AGENTS.md`, `PROGRESS.md` y el código actual antes
   de proponer cambios.
3. Usa el **prompt maestro** del final de este documento para iniciar una tarea.
4. Si falta un archivo o no hay acceso al código, proporciona el material o pide
   instrucciones para aplicar los cambios manualmente. No aceptes afirmaciones
   de ejecución o pruebas que el asistente no haya realizado.

**Importante:** Codex reconoce `AGENTS.md` como archivo de instrucciones al
colocarlo en la carpeta correcta. El prompt maestro también solicita su lectura
expresa para trabajar con ChatGPT u otras herramientas. Evita mantener copias
contradictorias de las mismas reglas.

En los Proyectos de ChatGPT, vuelve a adjuntar o actualizar los documentos
cuando los cambies localmente: no presupongas que una copia subida se actualiza
por sí sola.

### Abrir BeneficioFacil en tu computadora

Con Python 3 instalado, abre una terminal en la carpeta `BeneficioFacil` y
ejecuta estos comandos en macOS o Linux.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Si el navegador no se abre por sí solo, visita la dirección que aparece como
`Local URL` en la terminal. Para detener la aplicación, pulsa `Ctrl+C` en esa
misma terminal.

## 3. Ciclo de trabajo para cada tarea

1. **Revisar:** comprueba el estado del código y del registro de progreso;
   identifica la siguiente tarea autorizada en `AGENTS.md`.
2. **Planificar:** presenta un plan breve con criterios de éxito y pruebas;
   anótalo en el bloque correspondiente de `PROGRESS.md` **antes** de
   implementar. Si el registro está vacío, crea su estructura en ese momento.
3. **Implementar:** trabaja solo en la tarea actual, con código fácil de leer.
4. **Verificar:** ejecuta las pruebas posibles y explica las pruebas manuales
   restantes, con sus resultados esperados. Registra éxitos, fallos y tareas
   pendientes sin inventar ni alucinar resultados.
5. **Cerrar:** resume lo realizado y muestra los comandos de Git pertinentes
   para revisar y guardar *solo* los archivos de esa tarea. El usuario decide
   si ejecuta el commit y cuándo avanzar a la siguiente tarea.

El detalle de comentarios, pruebas, seguridad y cierre está en
`AGENTS.md`; evita repetir esas reglas en cada solicitud.

## 4. Preparar y utilizar Git

Git guarda versiones locales del proyecto; GitHub permite alojar una copia
remota si decides utilizarlo. Son herramientas distintas.

**Para configurar Git por primera vez**, usa este mensaje:

> Comprueba si Git está instalado y si esta carpeta ya es un repositorio.
> Explícame en español cómo instalarlo o actualizarlo si hace falta,
> configurar mi nombre y correo, e inicializar el repositorio **solo si no
> existe**. Revisa `.gitignore` para excluir `.venv/`, cachés, credenciales,
> archivos `.env`, secretos de Streamlit y bases de datos locales con datos
> privados. No ejecutes commits, cambios de rama ni conexiones remotas sin
> pedirme permiso.


**Para publicar en GitHub cuando lo decidas**, usa este mensaje:

> Guíame para crear un repositorio vacío en GitHub, sin README, licencia ni
> `.gitignore` generados allí. Antes de darme comandos, comprueba la rama local
> y si ya hay un remoto `origin`. Explica cómo autenticarme con un gestor de
> credenciales o un token sin exponer secretos y cómo hacer el primer `push`.
> No publiques nada por tu cuenta.

Para avances posteriores, solicita las instrucciones de `push` según el
estado real de la rama y del remoto; no es necesario reinstalar ni
reconfigurar Git en cada tarea.

## 5. Prompt maestro reutilizable

Copia el siguiente texto al comenzar una sesión de trabajo:

> Actúa como desarrollador experto en Python y Streamlit y como mi instructor
> de programación. Estoy aprendiendo con ChatGPT y Codex y quiero avanzar
> mediante tareas pequeñas, explicadas en español claro.
>
> Antes de actuar, lee `AGENTS.md`, `README.md` y los archivos
> actuales del proyecto. Si no tienes acceso a alguno, dilo; no supongas su
> contenido. Confirma cuál de las cinco tareas corresponde y qué se ha hecho.
>
> Propón un plan corto y las pruebas previstas. Antes de programar, regístralos
> en `PROGRESS.md`, según las reglas de `AGENTS.md`. Implementa
> solamente la tarea que he autorizado, explica el código importante y verifica
> lo que puedas comprobar de verdad.
>
> Al terminar, resume los cambios, indica cómo probarlos paso a paso, registra
> los resultados y dame comandos de Git adaptados a los archivos modificados.
> No realices commits ni `push` sin mi autorización explícita. Si la tarea no
> se pudo verificar, indícalo antes de proponer avanzar.

## Referencias oficiales

- [Instrucciones `AGENTS.md` de Codex](https://developers.openai.com/codex/guides/agents-md)
- [Proyectos de ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- [Servicios web de DailyMed](https://dailymed.nlm.nih.gov/dailymed/app-support-web-services.cfm)
