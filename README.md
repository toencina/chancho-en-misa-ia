# 🧀 Chancho en Misa IA

[![Aplicación en Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://chancho-en-misa-ia.streamlit.app/)

Agente inteligente basado en recuperación aumentada por generación (RAG) para consultar la documentación interna de **Chancho en Misa**, una empresa familiar dedicada a la comercialización de quesos artesanales, huevos de campo y miel natural.

🔗 **Aplicación desplegada:**  
https://chancho-en-misa-ia.streamlit.app/

---

## 📋 Descripción del proyecto

Chancho en Misa administra información relacionada con sus productos, precios, stock referencial, conservación, medios de pago, preparación de pedidos, entregas y políticas de devolución.

Esta información puede estar distribuida en documentos y planillas, dificultando que los colaboradores encuentren rápidamente una respuesta.

**Chancho en Misa IA** centraliza esta documentación y permite realizar preguntas en lenguaje natural. El agente busca los fragmentos más relevantes dentro de un manual operativo en PDF y un catálogo de productos en CSV. Posteriormente, utiliza un modelo de Gemini para generar una respuesta basada exclusivamente en el contenido recuperado.

Cuando la información solicitada no se encuentra en la documentación, el agente lo informa expresamente en lugar de inventar una respuesta.

---

## 🎯 Objetivos

- Facilitar la consulta de información interna del negocio.
- Procesar información contenida en documentos PDF y CSV.
- Responder preguntas en lenguaje natural.
- Mostrar las fuentes documentales utilizadas.
- Evitar respuestas sin respaldo en la base de conocimiento.
- Proporcionar una aplicación web pública y sencilla de utilizar.

---

## 🏗️ Arquitectura

```mermaid
flowchart TD
    A[Manual operativo PDF] --> C[Extracción y normalización]
    B[Catálogo de productos CSV] --> C
    C --> D[División en fragmentos]
    D --> E[Vectorización TF-IDF]
    F[Pregunta del usuario] --> G[Búsqueda por similitud]
    E --> G
    G --> H[Fragmentos relevantes]
    H --> I[Modelo Gemini]
    F --> I
    I --> J[Respuesta basada en documentos]
    J --> K[Interfaz Streamlit]
```

### Flujo de funcionamiento

1. La aplicación lee el manual operativo en PDF mediante PyPDF.
2. Cada página del PDF se divide en fragmentos de texto.
3. El catálogo CSV se transforma en fragmentos consultables por producto.
4. Los textos se convierten en vectores mediante TF-IDF.
5. La pregunta del usuario se compara con los documentos mediante similitud de coseno.
6. Los fragmentos más relacionados se entregan al modelo Gemini.
7. Gemini responde utilizando únicamente el contexto recuperado.
8. La aplicación muestra la respuesta, las fuentes y la evidencia documental.

---

## 🧠 Enfoque RAG

El proyecto utiliza un enfoque de **Retrieval-Augmented Generation**:

- **Retrieval:** recuperación de los fragmentos más relevantes mediante TF-IDF y similitud de coseno.
- **Augmentation:** incorporación de los fragmentos recuperados en el contexto enviado al modelo.
- **Generation:** generación de una respuesta clara mediante Gemini.

El modelo recibe instrucciones para no inventar productos, precios, políticas o condiciones que no aparezcan en los documentos.

---

## 🛠️ Tecnologías utilizadas

- **Python**
- **Streamlit**
- **Google Gen AI SDK**
- **Gemini**
- **PyPDF**
- **Pandas**
- **Scikit-learn**
- **ReportLab**
- **Git y GitHub**
- **Streamlit Community Cloud**

---

## 📚 Base de conocimiento

El agente utiliza los siguientes archivos:

### `manual_operativo_chancho_en_misa.pdf`

Incluye información sobre:

- Descripción del negocio.
- Productos comercializados.
- Recepción y preparación de pedidos.
- Medios de pago.
- Conservación de productos.
- Entregas y retiros.
- Cambios y devoluciones.
- Atención de consultas y reclamos.
- Preguntas frecuentes.

### `catalogo_productos.csv`

Contiene información estructurada de los productos:

- Código.
- Nombre.
- Categoría.
- Presentación.
- Precio.
- Stock referencial.
- Condiciones de conservación.
- Descripción.

> Los datos comerciales utilizados en este prototipo son demostrativos y pueden reemplazarse por información real del negocio.

---

## 💬 Ejemplos de preguntas

El agente puede responder preguntas como:

- ¿Qué productos vende Chancho en Misa?
- ¿Cuál es el precio del queso fresco artesanal?
- ¿Cuánto stock referencial hay de miel?
- ¿Qué productos necesitan refrigeración?
- ¿Cómo se debe conservar la miel?
- ¿Qué medios de pago se aceptan?
- ¿Con cuánta anticipación se debe realizar un pedido?
- ¿Qué debo hacer si un producto llega dañado?
- ¿Es posible retirar un pedido?

---

## ✅ Ejemplos de respuestas

### Pregunta

> ¿Cuál es el precio del queso fresco artesanal?

### Respuesta esperada

> El precio del queso fresco artesanal de 500 gramos es de $5.500 pesos chilenos. El producto posee un stock referencial de 12 unidades, el cual debe confirmarse antes de comprometer una venta.

Fuente: catálogo de productos, código QUE-001.

---

### Pregunta

> ¿Qué debo hacer si un producto llega dañado?

### Respuesta esperada

> El cliente debe informar el problema dentro de las primeras 24 horas desde la recepción, indicando su nombre, el producto afectado y una descripción del problema. Cuando corresponda, se puede solicitar una fotografía. Después de revisar el caso, se puede ofrecer reemplazo, reposición o devolución del monto correspondiente.

Fuente: manual operativo.

---

### Pregunta fuera de la documentación

> ¿Chancho en Misa vende pan?

### Respuesta esperada

> No encontré esa información en la documentación de Chancho en Misa.

---

## 🖼️ Evidencia del despliegue

La aplicación está desplegada públicamente mediante Streamlit Community Cloud.

![Chancho en Misa IA funcionando en Streamlit](assets/captura_aplicacion.png)

🔗 https://chancho-en-misa-ia.streamlit.app/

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

## 🚀 Ejecución local

### 1. Clonar el repositorio

```bash
git clone https://github.com/toencina/chancho-en-misa-ia.git
cd chancho-en-misa-ia
```

### 2. Crear un entorno virtual

En Windows:

```bash
python -m venv .venv
```

### 3. Activar el entorno

En PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

En Git Bash:

```bash
source .venv/Scripts/activate
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar la API key

Crear el archivo:

```text
.streamlit/secrets.toml
```

Agregar:

```toml
GEMINI_API_KEY = "TU_API_KEY"
```

Este archivo está excluido del repositorio mediante `.gitignore`.

### 6. Ejecutar la aplicación

```bash
python -m streamlit run app.py
```

La aplicación estará disponible localmente en:

```text
http://localhost:8501
```

---

## 🔐 Seguridad

La API key de Gemini no se encuentra almacenada en el repositorio.

- En desarrollo local se utiliza `.streamlit/secrets.toml`.
- En Streamlit Community Cloud se utiliza el administrador de secretos.
- El archivo local de secretos está excluido mediante `.gitignore`.

---

## ⚠️ Limitaciones actuales

- El stock corresponde a valores referenciales y no se actualiza en tiempo real.
- El agente no registra ventas ni modifica inventario.
- El agente no realiza pagos, reservas ni despachos.
- La base de conocimiento utiliza documentos previamente incorporados al proyecto.
- La calidad de la respuesta depende del contenido disponible en los documentos.

---

## 🔮 Posibles mejoras

- Incorporar actualización de stock desde una base de datos.
- Permitir la carga de nuevos documentos desde la interfaz.
- Añadir otros formatos como Word, Excel y Markdown.
- Implementar búsqueda semántica mediante embeddings.
- Agregar autenticación para funciones administrativas.
- Integrar pedidos con una plataforma de comercio electrónico.

---

## 👨‍💻 Autor

Proyecto desarrollado por **Francisco López** para el Challenge Alura Agente.

Repositorio:

https://github.com/toencina/chancho-en-misa-ia