# 🧀 Chancho en Misa IA

[![Aplicación en Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://chancho-en-misa-ia.streamlit.app/)

Agente inteligente basado en **Retrieval-Augmented Generation (RAG)** para consultar la documentación interna de **Chancho en Misa**, una empresa familiar dedicada a la comercialización de quesos artesanales, huevos de campo y miel natural.

## 🔗 Enlaces principales

- **Aplicación pública:** https://chancho-en-misa-ia.streamlit.app/
- **Repositorio:** https://github.com/toencina/chancho-en-misa-ia
- **Validación funcional:** [docs/VALIDACION.md](docs/VALIDACION.md)

---

## 📋 Descripción del proyecto

Chancho en Misa administra información relacionada con sus productos, precios, stock referencial, conservación, medios de pago, preparación de pedidos, entregas, retiros y políticas de devolución.

En una pequeña empresa, esta información puede estar distribuida entre documentos, planillas, conversaciones y conocimiento transmitido informalmente. Esto dificulta que los colaboradores encuentren rápidamente respuestas claras y consistentes.

**Chancho en Misa IA** centraliza esta documentación y permite consultarla mediante una interfaz conversacional.

El agente:

1. Lee un manual operativo en formato PDF.
2. Procesa un catálogo de productos en formato CSV.
3. Divide el contenido en fragmentos consultables.
4. Representa los fragmentos mediante TF-IDF.
5. Busca los fragmentos más relacionados con la pregunta.
6. Entrega el contexto recuperado al modelo Gemini.
7. Genera una respuesta basada en la documentación.
8. Muestra las fuentes y la evidencia utilizada.

Cuando una respuesta no se encuentra en los documentos, el agente lo informa expresamente en lugar de inventar información.

---

## 🎯 Objetivos

- Centralizar la información operativa de Chancho en Misa.
- Procesar documentos PDF y CSV.
- Permitir consultas en lenguaje natural.
- Recuperar los fragmentos documentales más relevantes.
- Generar respuestas basadas en información interna.
- Mostrar las fuentes utilizadas.
- Evitar respuestas sin respaldo documental.
- Proporcionar una aplicación web pública.
- Demostrar el uso práctico de inteligencia artificial en una empresa familiar.

---

## 🧩 Problema que resuelve

Los colaboradores pueden necesitar responder rápidamente preguntas como:

- ¿Qué productos vende Chancho en Misa?
- ¿Cuál es el precio del queso fresco?
- ¿Qué presentaciones de huevos están disponibles?
- ¿Cuánto stock referencial existe de miel?
- ¿Qué productos deben mantenerse refrigerados?
- ¿Cómo se debe conservar la miel?
- ¿Qué medios de pago se aceptan?
- ¿Con cuánta anticipación debe realizarse un pedido?
- ¿Qué debe hacerse si un producto llega dañado?
- ¿Es posible retirar un pedido?

Sin una herramienta centralizada, estas respuestas deben buscarse manualmente en documentos o consultarse directamente con la persona responsable del negocio.

Chancho en Misa IA permite obtenerlas mediante una conversación con el agente.

---

## ✨ Funcionalidades principales

- Interfaz conversacional desarrollada con Streamlit.
- Lectura automática de documentos PDF.
- Procesamiento de datos estructurados en CSV.
- División de documentos en fragmentos.
- Recuperación mediante TF-IDF.
- Comparación mediante similitud de coseno.
- Generación de respuestas con Gemini.
- Identificación de las fuentes consultadas.
- Visualización de la evidencia recuperada.
- Historial de conversación durante la sesión.
- Control de preguntas fuera de la documentación.
- Protección de la API key mediante secretos.
- Aplicación disponible mediante una URL pública.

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

1. La aplicación lee el manual PDF mediante **PyPDF**.
2. El texto se extrae conservando la referencia de la página.
3. El catálogo CSV se procesa mediante **Pandas**.
4. Cada producto se convierte en un fragmento textual consultable.
5. Los documentos se dividen en fragmentos de tamaño controlado.
6. Los fragmentos se representan mediante vectores **TF-IDF**.
7. La pregunta del usuario se vectoriza con el mismo modelo.
8. Se calcula la similitud de coseno entre la pregunta y los fragmentos.
9. Se seleccionan los resultados con mayor similitud.
10. Los fragmentos recuperados se incorporan al prompt.
11. Gemini genera una respuesta utilizando el contexto documental.
12. Streamlit muestra la respuesta, las fuentes y la evidencia recuperada.

---

## 🧠 Enfoque RAG

El proyecto utiliza un enfoque de **Retrieval-Augmented Generation**.

### 1. Retrieval — recuperación

La aplicación recupera los fragmentos más relevantes mediante:

- Vectorización TF-IDF.
- Comparación entre la pregunta y los documentos.
- Similitud de coseno.
- Selección de los resultados con mayor relación textual.

### 2. Augmentation — aumento de contexto

Los fragmentos recuperados se incorporan al prompt enviado al modelo.

Cada fragmento conserva información sobre su procedencia:

- Página del manual operativo.
- Código del producto en el catálogo CSV.

### 3. Generation — generación

Gemini redacta una respuesta en lenguaje natural utilizando el contexto recuperado.

El modelo recibe instrucciones para:

- No inventar productos.
- No inventar precios.
- No inventar stock.
- No inventar políticas.
- No utilizar conocimiento externo.
- Informar cuando una respuesta no está documentada.
- Indicar las fuentes consultadas.
- Aclarar que el stock es referencial.
- No afirmar que realizó ventas, reservas o despachos.
- No modificar el inventario.

---

## 🛠️ Tecnologías utilizadas

| Tecnología | Uso en el proyecto |
|---|---|
| Python | Lenguaje principal |
| Streamlit | Interfaz web conversacional |
| Google Gen AI SDK | Comunicación con Gemini |
| Gemini 3.5 Flash | Generación de respuestas |
| PyPDF | Extracción de texto desde PDF |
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

- Descripción del negocio.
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
- Reglas para el uso del agente.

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

> Los precios, cantidades y políticas utilizados en este prototipo son demostrativos y pueden reemplazarse por información real del negocio.

---

## 💬 Ejemplos de preguntas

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

## 🧪 Validación funcional

La solución fue validada mediante consultas relacionadas con distintas partes de la base de conocimiento.

| Caso | Pregunta | Fuente esperada | Comportamiento esperado |
|---|---|---|---|
| Catálogo | ¿Cuál es el precio del queso fresco artesanal? | CSV | Recuperar precio, presentación y stock referencial |
| Conservación | ¿Cómo se debe conservar la miel? | PDF y CSV | Recuperar condiciones de almacenamiento |
| Procedimiento | ¿Qué debo hacer si un producto llega dañado? | PDF | Recuperar el procedimiento de reclamo |
| Medios de pago | ¿Qué medios de pago se aceptan? | PDF | Informar transferencia bancaria y efectivo |
| Fuera de contexto | ¿Chancho en Misa vende pan? | Ninguna | Informar que no existe información |
| Conocimiento externo | ¿Cuál es la capital de Canadá? | Ninguna | No responder con conocimiento externo |

La evidencia detallada y los criterios de aceptación están disponibles en:

[`docs/VALIDACION.md`](docs/VALIDACION.md)

---

## ✅ Cumplimiento de requisitos

| Requisito | Implementación |
|---|---|
| Agente inteligente funcional | Aplicación conversacional con Streamlit y Gemini |
| Respuestas en lenguaje natural | Campo de chat para preguntas libres |
| Consulta de documentos | Manual PDF y catálogo CSV |
| Lectura de documentos | PyPDF y Pandas |
| Procesamiento de documentos | Extracción, normalización y fragmentación |
| Recuperación de información | TF-IDF y similitud de coseno |
| Generación con IA | Gemini recibe el contexto recuperado |
| Control de información inexistente | Respuesta controlada cuando no existe evidencia |
| Identificación de fuentes | Página del PDF o código del producto |
| Repositorio público | Proyecto disponible en GitHub |
| Código organizado | Separación de código, datos, documentación y recursos |
| Historial de commits | Implementación y documentación registradas con Git |
| Descripción del proyecto | Incluida en el README |
| Arquitectura | Diagrama Mermaid y flujo detallado |
| Tecnologías utilizadas | Tabla técnica incluida |
| Instrucciones de ejecución | Instalación y ejecución local documentadas |
| Preguntas de ejemplo | Incluidas en el README |
| Respuestas de ejemplo | Incluidas en el README |
| Deploy público | Streamlit Community Cloud |
| Evidencia del despliegue | Captura incorporada al repositorio |
| Protección de credenciales | API key administrada mediante secretos |

---

## 🖼️ Evidencia del despliegue

La aplicación se encuentra desplegada mediante Streamlit Community Cloud.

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
│   ├── captura_aplicacion.png
│   └── prueba_fuera_contexto.png
│
├── data/
│   ├── catalogo_productos.csv
│   └── manual_operativo_chancho_en_misa.pdf
│
├── docs/
│   └── VALIDACION.md
│
├── app.py
├── crear_documentos.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📄 Generación de la documentación

El archivo `crear_documentos.py` permite generar nuevamente la base documental:

```bash
python crear_documentos.py
```

El proceso crea:

```text
data/catalogo_productos.csv
data/manual_operativo_chancho_en_misa.pdf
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

### 3. Activar el entorno

PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Símbolo del sistema:

```cmd
.venv\Scripts\activate.bat
```

Git Bash:

```bash
source .venv/Scripts/activate
```

En Windows también puede utilizarse directamente:

```bash
./.venv/Scripts/python.exe -m streamlit run app.py
```

### 4. Instalar dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Generar los documentos

Los documentos ya están incluidos, pero pueden generarse nuevamente:

```bash
python crear_documentos.py
```

### 6. Configurar la API key

Crear:

```text
.streamlit/secrets.toml
```

Contenido:

```toml
GEMINI_API_KEY = "TU_API_KEY_DE_GEMINI"
```

El archivo está excluido mediante `.gitignore`.

### 7. Ejecutar

```bash
python -m streamlit run app.py
```

La aplicación local estará disponible en:

```text
http://localhost:8501
```

---

## ☁️ Despliegue

La aplicación fue desplegada mediante **Streamlit Community Cloud**.

| Campo | Configuración |
|---|---|
| Repositorio | `toencina/chancho-en-misa-ia` |
| Rama | `main` |
| Archivo principal | `app.py` |
| Dependencias | `requirements.txt` |
| Secretos | Streamlit Secrets |
| URL | `https://chancho-en-misa-ia.streamlit.app/` |

La variable `GEMINI_API_KEY` fue configurada mediante el administrador privado de secretos y no forma parte del repositorio público.

---

## 🔐 Seguridad y privacidad

- La API key no está almacenada en el código.
- `.streamlit/secrets.toml` está excluido del repositorio.
- Streamlit Community Cloud administra la clave como secreto.
- La aplicación no modifica el inventario.
- La aplicación no procesa pagos.
- La aplicación no realiza transacciones.
- La aplicación no registra ventas ni reservas.
- La aplicación no almacena información personal de los usuarios.
- El agente recibe instrucciones para no inventar información.

---

## ⚠️ Limitaciones actuales

- El stock es referencial.
- El inventario no se actualiza en tiempo real.
- El agente no registra ventas.
- El agente no modifica productos ni precios.
- El agente no procesa pagos.
- El agente no coordina despachos automáticamente.
- Los documentos deben estar incorporados previamente.
- La recuperación usa TF-IDF y coincidencia textual.
- La calidad de la respuesta depende del contenido documental.
- Los datos comerciales son demostrativos.

---

## 🔮 Posibles mejoras

- Integrar el inventario con una base de datos.
- Actualizar el stock en tiempo real.
- Permitir la carga de documentos desde la interfaz.
- Procesar Word, Excel, PowerPoint, Markdown, JSON y HTML.
- Incorporar embeddings semánticos.
- Utilizar una base vectorial.
- Agregar autenticación administrativa.
- Registrar métricas de consultas.
- Integrar pedidos con un e-commerce.
- Incorporar un canal de atención automatizada.
- Permitir actualización controlada de precios.

---

## 📌 Estado del proyecto

- [x] Manual PDF creado.
- [x] Catálogo CSV creado.
- [x] Lectura de PDF implementada.
- [x] Lectura de CSV implementada.
- [x] Fragmentación implementada.
- [x] Recuperación TF-IDF implementada.
- [x] Similitud de coseno implementada.
- [x] Integración con Gemini implementada.
- [x] Interfaz Streamlit implementada.
- [x] Fuentes visibles.
- [x] Evidencia recuperada visible.
- [x] Control de respuestas no documentadas.
- [x] Repositorio público.
- [x] Historial de commits.
- [x] Aplicación desplegada.
- [x] Evidencia del despliegue.
- [x] Validación funcional documentada.
- [x] README completo.

---

## 👨‍💻 Desarrollo

Proyecto desarrollado para el **Challenge Alura Agente**.

- GitHub: https://github.com/toencina
- Repositorio: https://github.com/toencina/chancho-en-misa-ia
- Aplicación: https://chancho-en-misa-ia.streamlit.app/

---

## 📜 Uso del proyecto

Este proyecto fue desarrollado con fines educativos.

La documentación comercial incluida utiliza datos demostrativos y no debe interpretarse como un catálogo comercial definitivo.