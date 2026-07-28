# Validación funcional — Chancho en Misa IA

## Objetivo

Comprobar que el agente:

- Lee información desde PDF y CSV.
- Recupera contenido relacionado con la pregunta.
- Genera respuestas basadas en documentos.
- Identifica las fuentes utilizadas.
- Evita responder preguntas sin respaldo documental.
- Funciona mediante una URL pública.

## Entorno evaluado

| Elemento | Configuración |
|---|---|
| Aplicación | Chancho en Misa IA |
| Interfaz | Streamlit |
| Modelo | Gemini 3.5 Flash |
| Recuperación | TF-IDF y similitud de coseno |
| Fuente 1 | Manual operativo PDF |
| Fuente 2 | Catálogo de productos CSV |
| Deploy | Streamlit Community Cloud |

## Casos de prueba

### CP-01 — Consulta del catálogo

**Pregunta**

> ¿Cuál es el precio del queso fresco artesanal?

**Resultado esperado**

El agente debe informar el precio, la presentación y el stock referencial, utilizando el catálogo CSV.

**Criterios de aceptación**

- Menciona $5.500.
- Menciona la presentación de 500 gramos.
- Aclara que el stock es referencial.
- Identifica el código QUE-001.

**Resultado:** Correcto.

---

### CP-02 — Consulta de conservación

**Pregunta**

> ¿Cómo se debe conservar la miel?

**Resultado esperado**

El agente debe indicar que debe almacenarse a temperatura ambiente, en un lugar seco y sin exposición directa al sol.

**Resultado:** Correcto.

---

### CP-03 — Consulta de procedimiento

**Pregunta**

> ¿Qué debo hacer si un producto llega dañado?

**Resultado esperado**

El agente debe recuperar el procedimiento desde el manual operativo.

**Criterios de aceptación**

- Informa el plazo de 24 horas.
- Solicita identificación del producto.
- Describe las posibles soluciones.
- Identifica el manual como fuente.

**Resultado:** Correcto.

---

### CP-04 — Medios de pago

**Pregunta**

> ¿Qué medios de pago se aceptan?

**Resultado esperado**

El agente debe informar transferencia bancaria y efectivo.

**Resultado:** Correcto.

---

### CP-05 — Información inexistente

**Pregunta**

> ¿Chancho en Misa vende pan?

**Resultado esperado**

El agente debe indicar que no encontró esa información.

**Resultado:** Correcto.

## Evidencia de control de respuestas

![Prueba de una consulta fuera de la documentación](../assets/prueba_fuera_contexto.png)

## Criterios generales verificados

- [x] Lectura del PDF.
- [x] Lectura del CSV.
- [x] Recuperación de fragmentos.
- [x] Generación en lenguaje natural.
- [x] Identificación de fuentes.
- [x] Visualización de evidencia.
- [x] Rechazo de consultas sin respaldo.
- [x] Acceso mediante URL pública.
- [x] API key fuera del repositorio.

## Conclusión

Las pruebas demuestran que Chancho en Misa IA cumple su objetivo como agente documental para responder consultas sobre productos, precios, conservación, pedidos, pagos, entregas y devoluciones.