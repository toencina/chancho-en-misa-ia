# 🧀 Chancho en Misa IA

[![Aplicación en Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://chancho-en-misa-ia.streamlit.app/)

Agente inteligente basado en recuperación aumentada por generación para consultar la documentación interna de **Chancho en Misa**, una empresa familiar dedicada a la comercialización de quesos artesanales, huevos de campo y miel natural.

## 🔗 Enlaces principales

- **Aplicación desplegada:** https://chancho-en-misa-ia.streamlit.app/
- **Repositorio público:** https://github.com/toencina/chancho-en-misa-ia

---

## 📋 Descripción del proyecto

Chancho en Misa administra información relacionada con sus productos, precios, stock referencial, conservación, medios de pago, preparación de pedidos, entregas, retiros y políticas de devolución.

En una empresa pequeña, esta información puede encontrarse distribuida entre documentos, planillas y conocimiento transmitido de manera informal. Esto dificulta que los colaboradores encuentren rápidamente una respuesta clara y actualizada.

**Chancho en Misa IA** centraliza esta documentación y permite realizar preguntas en lenguaje natural mediante una interfaz conversacional.

El agente:

1. Lee un manual operativo en formato PDF.
2. Procesa un catálogo de productos en formato CSV.
3. Divide el contenido en fragmentos consultables.
4. Recupera los fragmentos más relacionados con la pregunta.
5. Envía el contexto recuperado al modelo Gemini.
6. Genera una respuesta basada exclusivamente en la documentación.
7. Muestra las fuentes y la evidencia utilizada.

Cuando la respuesta no se encuentra en los documentos, el agente lo informa expresamente en lugar de inventar información.

---

## 🎯 Objetivos

- Facilitar la consulta de información interna de Chancho en Misa.
- Procesar información contenida en documentos PDF y CSV.
- Responder preguntas en lenguaje natural.
- Recuperar los fragmentos documentales más relevantes.
- Mostrar las fuentes utilizadas para generar cada respuesta.
- Evitar respuestas sin respaldo en la base de conocimiento.
- Entregar una aplicación web pública y sencilla de utilizar.
- Demostrar la aplicación práctica de inteligencia artificial en una empresa familiar.

---

## 🧩 Problema que resuelve

Los colaboradores pueden necesitar responder rápidamente preguntas como:

- ¿Qué productos vende la empresa?
- ¿Cuál es el precio del queso fresco?
- ¿Cuánto stock referencial existe de miel?
- ¿Qué productos deben mantenerse refrigerados?
- ¿Cómo debe conservarse la miel?
- ¿Qué medios de pago se aceptan?
- ¿Con cuánta anticipación debe realizarse un pedido?
- ¿Qué debe hacerse si un producto llega dañado?
- ¿Es posible retirar un pedido?

Sin una herramienta centralizada, estas respuestas deben buscarse manualmente en documentos o consultarse directamente a la persona responsable del negocio.

Chancho en Misa IA permite obtenerlas mediante una conversación con el agente.

---

## 🏗️ Arquitectura de la solución

```mermaid
flowchart TD
    A[Manual operativo PDF] --> C[Extracción y normalización]
    B[Catálogo de productos CSV] --> C

    C --> D[División en fragmentos]
    D --> E[Vectorización TF-IDF]

    F[Pregunta del usuario] --> G[Vectorización de la pregunta]
    G --> H[Búsqueda por similitud de coseno]
    E --> H

    H --> I[Fragmentos más relevantes]
    I --> J[Contexto documental]
    F --> K[Prompt del agente]
    J --> K

    K --> L[Modelo Gemini]
    L --> M[Respuesta basada en documentos]
    M --> N[Interfaz Streamlit]
    I --> O[Evidencia y fuentes]
    O --> N
```

---

## 🔄 Flujo de funcionamiento

1. La aplicación lee el archivo PDF mediante **PyPDF**.
2. El contenido se extrae conservando la referencia de la página.
3. El catálogo CSV se procesa mediante **Pandas**.
4. Cada producto se transforma en un fragmento textual consultable.
5. Los documentos se dividen en fragmentos de tamaño controlado.
6. Los fragmentos se representan mediante vectores **TF-IDF**.
7. La pregunta del usuario se vectoriza utilizando el mismo modelo.
8. Se calcula la similitud de coseno entre la pregunta y los documentos.
9. Se recuperan los fragmentos con mayor similitud.
10. Los fragmentos recuperados se incorporan al contexto del modelo Gemini.
11. Gemini genera una respuesta basada únicamente en la información entregada.
12. Streamlit muestra la respuesta, las fuentes y la evidencia recuperada.

---

## 🧠 Enfoque RAG

El proyecto utiliza un enfoque de **Retrieval-Augmented Generation**, también conocido como RAG.

### Retrieval — recuperación

La aplicación recupera los fragmentos más relevantes mediante:

- Vectorización TF-IDF.
- Comparación entre la pregunta y los documentos.
- Similitud de coseno.
- Selección de los resultados con mayor relación textual.

### Augmentation — aumento de contexto

Los fragmentos encontrados se incorporan al prompt enviado al modelo de inteligencia artificial.

Cada fragmento conserva información sobre su procedencia, como:

- Página del manual operativo.
- Código del producto en el catálogo CSV.

### Generation — generación

Gemini redacta una respuesta en lenguaje natural utilizando el contexto documental recuperado.

El modelo recibe instrucciones para:

- No inventar productos.
- No inventar precios.
- No inventar stock.
- No inventar políticas.
- No utilizar conocimiento externo.
- Informar cuando una respuesta no se encuentra en los documentos.
- Indicar las fuentes consultadas.
- Aclarar que el stock es referencial.
- No afirmar que realizó ventas, reservas, entregas o modificaciones de inventario.

---

## 🛠️ Tecnologías utilizadas

| Tecnología | Uso en el proyecto |
|---|---|
| Python | Lenguaje principal de desarrollo |
| Streamlit | Interfaz web conversacional |
| Google Gen AI SDK | Comunicación con Gemini |
| Gemini 3.5 Flash | Generación de respuestas |
| PyPDF | Extracción de texto desde el PDF |
| Pandas | Lectura y procesamiento del CSV |
| Scikit-learn | TF-IDF y similitud de coseno |
| ReportLab | Generación del manual PDF |
| Git | Control de versiones |
| GitHub | Repositorio público |
| Streamlit Community Cloud | Despliegue de la aplicación |

---

## 📚 Base de conocimiento

El agente utiliza dos fuentes principales.

### `manual_operativo_chancho_en_misa.pdf`

Contiene información sobre:

- Descripción de la empresa.
- Productos comercializados.
- Recepción de pedidos.
- Confirmación de disponibilidad.
- Medios de pago.
- Preparación de pedidos.
- Conservación de quesos.
- Conservación de huevos.
- Conservación de miel.
- Entregas y retiros.
- Cambios y devoluciones.
- Productos dañados.
- Atención de consultas.
- Gestión de reclamos.
- Preguntas frecuentes.
- Reglas para el uso del agente inteligente.

### `catalogo_productos.csv`

Contiene información estructurada de cada producto:

- Código.
- Nombre.
- Categoría.
- Presentación.
- Precio en pesos chilenos.
- Stock referencial.
- Condiciones de conservación.
- Descripción.

> Los precios, cantidades y políticas utilizados en este prototipo son demostrativos y pueden ser reemplazados por información real del negocio.

---

## 💬 Ejemplos de preguntas

El agente puede responder preguntas como:

- ¿Qué productos vende Chancho en Misa?
- ¿Cuál es el precio del queso fresco artesanal?
- ¿Cuál es el precio del queso mantecoso?
- ¿Qué presentaciones de huevos están disponibles?
- ¿Cuánto stock referencial hay de miel?
- ¿Qué productos necesitan refrigeración?
- ¿Cómo se debe conservar la miel?
- ¿La miel cristalizada está dañada?
- ¿Qué medios de pago se aceptan?
- ¿Con cuánta anticipación debe realizarse un pedido?
- ¿Cómo se prepara un pedido?
- ¿Qué debo hacer si un producto llega dañado?
- ¿Es posible retirar un pedido?
- ¿Qué información debe registrarse en un reclamo?

---

## ✅ Ejemplos de respuestas

### Consulta de catálogo

**Pregunta:**

> ¿Cuál es el precio del queso fresco artesanal?

**Respuesta esperada:**

> El queso fresco artesanal de 500 gramos tiene un precio de $5.500 pesos chilenos. El stock indicado es referencial y debe confirmarse antes de comprometer una venta.

**Fuente:**

> Catálogo de productos, código QUE-001.

---

### Consulta de conservación

**Pregunta:**

> ¿Cómo se debe conservar la miel?

**Respuesta esperada:**

> La miel debe mantenerse a temperatura ambiente, en un lugar seco, con el frasco bien cerrado y sin exposición directa al sol. La cristalización es un proceso natural y no significa que el producto esté en mal estado.

**Fuente:**

> Manual operativo de Chancho en Misa.

---

### Consulta de procedimiento

**Pregunta:**

> ¿Qué debo hacer si un producto llega dañado?

**Respuesta esperada:**

> El cliente debe informar el problema dentro de las primeras 24 horas desde la recepción. Debe indicar su nombre, el producto afectado y una descripción del problema. Cuando corresponda, se puede solicitar una fotografía. Después de verificar el caso, Chancho en Misa podrá ofrecer reemplazo, reposición o devolución del monto correspondiente.

**Fuente:**

> Manual operativo de Chancho en Misa.

---

### Consulta fuera de la documentación

**Pregunta:**

> ¿Chancho en Misa vende pan?

**Respuesta esperada:**

> No encontré esa información en la documentación de Chancho en Misa.

---

## 🧪 Pruebas funcionales realizadas

La aplicación fue validada mediante preguntas asociadas a distintas partes de la base de conocimiento.

| Tipo de prueba | Pregunta realizada | Resultado esperado | Resultado obtenido |
|---|---|---|---|
| Consulta de catálogo | ¿Cuál es el precio del queso fresco artesanal? | Recuperar precio, presentación, stock referencial y fuente del CSV | Correcto |
| Consulta de conservación | ¿Cómo se debe conservar la miel? | Recuperar las condiciones de almacenamiento | Correcto |
| Consulta de procedimiento | ¿Qué debo hacer si un producto llega dañado? | Recuperar el procedimiento desde el PDF | Correcto |
| Consulta de medios de pago | ¿Qué medios de pago se aceptan? | Informar transferencia bancaria y efectivo | Correcto |
| Consulta fuera de contexto | ¿Chancho en Misa vende pan? | Indicar que la información no aparece en la documentación | Correcto |
| Consulta de conocimiento externo | ¿Quién ganó el mundial de 2026? | No responder con información externa a los documentos | Correcto |

Las pruebas permiten comprobar:

- Recuperación de información estructurada desde CSV.
- Recuperación de información no estructurada desde PDF.
- Generación de respuestas mediante Gemini.
- Visualización de fuentes.
- Visualización de fragmentos recuperados.
- Control de respuestas sin respaldo documental.
- Prevención de acciones no soportadas.
- Funcionamiento de la aplicación en un entorno público.

---

## ✅ Cumplimiento de los requisitos del Challenge

| Requisito | Implementación en Chancho en Misa IA |
|---|---|
| Agente inteligente funcional | Aplicación conversacional desarrollada con Streamlit y Gemini |
| Respuestas en lenguaje natural | El usuario puede escribir preguntas libremente mediante un chat |
| Consulta de documentos | El agente consulta un PDF y un CSV |
| Lectura y procesamiento de documentos | PyPDF extrae el PDF y Pandas procesa el CSV |
| Recuperación de información | TF-IDF y similitud de coseno seleccionan los fragmentos relevantes |
| Respuestas basadas en documentación | Gemini recibe la pregunta y el contexto recuperado |
| Control de información inexistente | El agente informa cuando no encuentra una respuesta |
| Repositorio público | El proyecto está publicado en GitHub |
| Código organizado | Se separan código, documentos, configuración y evidencia visual |
| Historial de commits | El desarrollo y la documentación están registrados mediante Git |
| README con descripción | Se explica el problema, la solución y sus objetivos |
| Arquitectura | Se incluye un diagrama y el flujo de funcionamiento |
| Tecnologías utilizadas | Se documentan las bibliotecas y servicios empleados |
| Instrucciones de ejecución | Se explica cómo instalar y ejecutar el proyecto localmente |
| Preguntas de ejemplo | Se presentan preguntas que el agente puede resolver |
| Respuestas de ejemplo | Se muestran resultados esperados |
| Deploy público | La aplicación está desplegada en Streamlit Community Cloud |
| URL pública | La aplicación puede abrirse mediante un enlace web |
| Evidencia del despliegue | El README incluye una captura de la aplicación funcionando |
| Seguridad de credenciales | La API key no está almacenada en el repositorio |

---

## 🖼️ Evidencia del despliegue

La aplicación se encuentra desplegada públicamente mediante Streamlit Community Cloud.

![Chancho en Misa IA funcionando en Streamlit](assets/captura_aplicacion.png)

**URL pública:**

https://chancho-en-misa-ia.streamlit.app/

---

## 📁 Estructura del proyecto

```text
chancho-en-misa-ia/
│
├── .streamlit/
│   └── config.toml
│
├── assets/
│   └── captura_aplicacion.png
│
├── data/
│   ├── catalogo_productos.csv
│   └── manual_operativo_chancho_en_misa.pdf
│
├── app.py
├── crear_documentos.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📄 Generación de la documentación de demostración

El archivo `crear_documentos.py` permite generar nuevamente la base documental utilizada por el agente.

```bash
python crear_documentos.py
```

Este proceso crea los siguientes archivos dentro de la carpeta `data`:

```text
catalogo_productos.csv
manual_operativo_chancho_en_misa.pdf
```

Los documentos utilizan información demostrativa para representar los productos, procedimientos y políticas de Chancho en Misa.

---

## 🚀 Ejecución local

### 1. Clonar el repositorio

```bash
git clone https://github.com/toencina/chancho-en-misa-ia.git
cd chancho-en-misa-ia
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

En PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

En Símbolo del sistema:

```cmd
.venv\Scripts\activate.bat
```

En Git Bash:

```bash
source .venv/Scripts/activate
```

También es posible utilizar directamente el ejecutable del entorno sin activarlo:

```bash
./.venv/Scripts/python.exe -m streamlit run app.py
```

### 4. Instalar las dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Crear la documentación

Los archivos ya se encuentran incluidos en el repositorio, pero pueden generarse nuevamente con:

```bash
python crear_documentos.py
```

### 6. Configurar la API key

Crear el archivo:

```text
.streamlit/secrets.toml
```

Agregar el siguiente contenido:

```toml
GEMINI_API_KEY = "TU_API_KEY_DE_GEMINI"
```

El archivo `secrets.toml` no debe subirse al repositorio.

### 7. Ejecutar la aplicación

```bash
python -m streamlit run app.py
```

La aplicación estará disponible localmente en:

```text
http://localhost:8501
```

---

## ☁️ Despliegue

La aplicación fue desplegada mediante **Streamlit Community Cloud**.

Configuración utilizada:

| Campo | Valor |
|---|---|
| Repositorio | `toencina/chancho-en-misa-ia` |
| Rama | `main` |
| Archivo principal | `app.py` |
| Gestión de dependencias | `requirements.txt` |
| Gestión de secretos | Streamlit Secrets |
| URL | `https://chancho-en-misa-ia.streamlit.app/` |

La variable `GEMINI_API_KEY` fue configurada mediante el administrador privado de secretos de Streamlit y no forma parte del repositorio público.

---

## 🔐 Seguridad

La API key de Gemini no está almacenada en el repositorio.

Las medidas implementadas son:

- Uso de `.streamlit/secrets.toml` en el entorno local.
- Exclusión de `secrets.toml` mediante `.gitignore`.
- Uso del administrador de secretos de Streamlit Community Cloud.
- Ausencia de credenciales dentro de `app.py`.
- Ausencia de claves dentro de la documentación.
- La aplicación no permite modificar inventario.
- La aplicación no ejecuta pagos ni transacciones.
- La aplicación no almacena información personal de los usuarios.

---

## ⚠️ Limitaciones actuales

- El stock corresponde a valores referenciales.
- El inventario no se actualiza en tiempo real.
- El agente no registra ventas.
- El agente no modifica productos ni precios.
- El agente no realiza reservas.
- El agente no procesa pagos.
- El agente no coordina despachos de manera automática.
- La base de conocimiento está incorporada previamente en el repositorio.
- La recuperación se basa en TF-IDF y coincidencia textual.
- La calidad de las respuestas depende del contenido disponible en los documentos.
- Los datos comerciales utilizados son demostrativos.

---

## 🔮 Posibles mejoras

- Integrar el stock con una base de datos.
- Incorporar actualización de inventario en tiempo real.
- Permitir la carga de nuevos documentos desde la interfaz.
- Procesar archivos Word, Excel, PowerPoint, Markdown, JSON y HTML.
- Incorporar embeddings semánticos.
- Utilizar una base de datos vectorial.
- Agregar autenticación para funciones administrativas.
- Registrar métricas de consultas.
- Añadir un panel para administrar productos.
- Integrar pedidos con una plataforma de comercio electrónico.
- Incorporar atención automatizada mediante WhatsApp.
- Agregar una función de actualización controlada de precios.
- Permitir respuestas diferenciadas para colaboradores y clientes.

---

## 📌 Estado del proyecto

- [x] Documentación PDF creada.
- [x] Catálogo CSV creado.
- [x] Lectura de PDF implementada.
- [x] Lectura de CSV implementada.
- [x] División de documentos implementada.
- [x] Recuperación mediante TF-IDF implementada.
- [x] Similitud de coseno implementada.
- [x] Integración con Gemini implementada.
- [x] Interfaz Streamlit implementada.
- [x] Visualización de fuentes implementada.
- [x] Control de respuestas no documentadas implementado.
- [x] Repositorio público creado.
- [x] Aplicación desplegada.
- [x] Evidencia visual incorporada.
- [x] README completo.

---

## 👨‍💻 Autor

Proyecto desarrollado por **Tomás Encina** para el Challenge Alura Agente.

- GitHub: https://github.com/toencina
- Repositorio: https://github.com/toencina/chancho-en-misa-ia
- Aplicación: https://chancho-en-misa-ia.streamlit.app/

---

## 📜 Uso del proyecto

Este proyecto fue desarrollado con fines educativos como parte del Challenge Alura Agente.

La documentación comercial incluida utiliza datos demostrativos y no debe interpretarse como un catálogo comercial definitivo.