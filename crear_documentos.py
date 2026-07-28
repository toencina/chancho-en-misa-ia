from __future__ import annotations

import csv
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

CSV_PATH = DATA_DIR / "catalogo_productos.csv"
PDF_PATH = DATA_DIR / "manual_operativo_chancho_en_misa.pdf"


PRODUCTOS = [
    {
        "codigo": "QUE-001",
        "producto": "Queso fresco artesanal",
        "categoria": "Quesos",
        "presentacion": "Unidad de 500 gramos",
        "precio_clp": 5500,
        "stock_referencial": 12,
        "conservacion": "Mantener refrigerado entre 2 y 5 grados Celsius",
        "descripcion": (
            "Queso artesanal de textura suave y sabor delicado. "
            "Recomendado para desayunos, ensaladas y preparaciones frías."
        ),
    },
    {
        "codigo": "QUE-002",
        "producto": "Queso mantecoso artesanal",
        "categoria": "Quesos",
        "presentacion": "Unidad de 500 gramos",
        "precio_clp": 6500,
        "stock_referencial": 10,
        "conservacion": "Mantener refrigerado entre 2 y 5 grados Celsius",
        "descripcion": (
            "Queso de textura cremosa y sabor pronunciado. "
            "Apropiado para sándwiches, tablas y preparaciones calientes."
        ),
    },
    {
        "codigo": "HUE-001",
        "producto": "Huevos de campo",
        "categoria": "Huevos",
        "presentacion": "Bandeja de 30 unidades",
        "precio_clp": 7500,
        "stock_referencial": 18,
        "conservacion": (
            "Conservar en un lugar fresco, seco y protegido de cambios bruscos "
            "de temperatura"
        ),
        "descripcion": (
            "Huevos seleccionados provenientes de producción de campo. "
            "Se entregan revisados y ordenados en bandejas."
        ),
    },
    {
        "codigo": "HUE-002",
        "producto": "Huevos de campo",
        "categoria": "Huevos",
        "presentacion": "Media bandeja de 15 unidades",
        "precio_clp": 4000,
        "stock_referencial": 12,
        "conservacion": (
            "Conservar en un lugar fresco, seco y protegido de cambios bruscos "
            "de temperatura"
        ),
        "descripcion": (
            "Presentación pequeña de huevos de campo para clientes que requieren "
            "una menor cantidad."
        ),
    },
    {
        "codigo": "MIE-001",
        "producto": "Miel multifloral",
        "categoria": "Miel",
        "presentacion": "Frasco de 500 gramos",
        "precio_clp": 6000,
        "stock_referencial": 15,
        "conservacion": (
            "Mantener a temperatura ambiente, en un lugar seco y sin exposición "
            "directa al sol"
        ),
        "descripcion": (
            "Miel natural de origen multifloral. Su color y textura pueden variar "
            "según la temporada."
        ),
    },
    {
        "codigo": "MIE-002",
        "producto": "Miel multifloral",
        "categoria": "Miel",
        "presentacion": "Frasco de 1 kilogramo",
        "precio_clp": 10500,
        "stock_referencial": 8,
        "conservacion": (
            "Mantener a temperatura ambiente, en un lugar seco y sin exposición "
            "directa al sol"
        ),
        "descripcion": (
            "Formato familiar de miel natural multifloral. La cristalización es "
            "un proceso natural y no implica deterioro del producto."
        ),
    },
]


def crear_catalogo_csv() -> None:
    """Genera el catálogo estructurado de productos."""

    columnas = [
        "codigo",
        "producto",
        "categoria",
        "presentacion",
        "precio_clp",
        "stock_referencial",
        "conservacion",
        "descripcion",
    ]

    with CSV_PATH.open("w", encoding="utf-8-sig", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(PRODUCTOS)

    print(f"CSV creado correctamente: {CSV_PATH}")


def agregar_seccion(
    elementos: list,
    titulo: str,
    contenido: list[str],
    estilos: dict,
) -> None:
    """Agrega una sección con título y párrafos al PDF."""

    elementos.append(Paragraph(titulo, estilos["seccion"]))
    elementos.append(Spacer(1, 0.15 * cm))

    for parrafo in contenido:
        elementos.append(Paragraph(parrafo, estilos["cuerpo"]))
        elementos.append(Spacer(1, 0.18 * cm))

    elementos.append(Spacer(1, 0.25 * cm))


def crear_manual_pdf() -> None:
    """Genera el manual operativo utilizado como base documental."""

    documento = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=1.8 * cm,
        bottomMargin=1.8 * cm,
        title="Manual Operativo Chancho en Misa",
        author="Proyecto Challenge Alura Agente",
    )

    estilos_base = getSampleStyleSheet()

    estilos = {
        "titulo": ParagraphStyle(
            "TituloPersonalizado",
            parent=estilos_base["Title"],
            fontName="Helvetica-Bold",
            fontSize=22,
            leading=27,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#6B3E26"),
            spaceAfter=12,
        ),
        "subtitulo": ParagraphStyle(
            "SubtituloPersonalizado",
            parent=estilos_base["Normal"],
            fontName="Helvetica",
            fontSize=11,
            leading=15,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#555555"),
            spaceAfter=10,
        ),
        "seccion": ParagraphStyle(
            "SeccionPersonalizada",
            parent=estilos_base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=15,
            leading=18,
            textColor=colors.HexColor("#8A4F2D"),
            spaceBefore=7,
            spaceAfter=5,
        ),
        "cuerpo": ParagraphStyle(
            "CuerpoPersonalizado",
            parent=estilos_base["BodyText"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=15,
            textColor=colors.HexColor("#222222"),
            alignment=0,
        ),
        "nota": ParagraphStyle(
            "NotaPersonalizada",
            parent=estilos_base["BodyText"],
            fontName="Helvetica-Oblique",
            fontSize=9,
            leading=13,
            textColor=colors.HexColor("#666666"),
        ),
    }

    elementos = []

    elementos.append(Spacer(1, 1.2 * cm))
    elementos.append(Paragraph("CHANCHO EN MISA", estilos["titulo"]))
    elementos.append(
        Paragraph(
            "Manual operativo y base de conocimiento corporativa",
            estilos["subtitulo"],
        )
    )
    elementos.append(Spacer(1, 0.6 * cm))
    elementos.append(
        Paragraph(
            "Documento preparado para el prototipo de agente inteligente "
            "del Challenge Alura Agente.",
            estilos["nota"],
        )
    )
    elementos.append(Spacer(1, 1 * cm))

    agregar_seccion(
        elementos,
        "1. Descripción del negocio",
        [
            (
                "<b>Chancho en Misa</b> es una empresa familiar dedicada a la "
                "comercialización de productos alimenticios seleccionados, "
                "principalmente quesos artesanales, huevos de campo y miel natural."
            ),
            (
                "El negocio busca ofrecer productos de buena calidad mediante una "
                "atención cercana, sencilla y responsable. La información incluida "
                "en este documento permite orientar a los colaboradores en la "
                "atención de clientes, preparación de pedidos, conservación de los "
                "productos y gestión de situaciones frecuentes."
            ),
        ],
        estilos,
    )

    agregar_seccion(
        elementos,
        "2. Productos comercializados",
        [
            (
                "La empresa comercializa tres categorías principales: "
                "<b>quesos artesanales, huevos de campo y miel multifloral</b>."
            ),
            (
                "Los quesos se ofrecen en formatos de aproximadamente 500 gramos. "
                "Los huevos se comercializan en bandejas de 30 unidades y medias "
                "bandejas de 15 unidades. La miel se ofrece en frascos de "
                "500 gramos y de 1 kilogramo."
            ),
            (
                "Los precios y el stock referencial de cada producto se encuentran "
                "en el archivo <b>catalogo_productos.csv</b>. Debido a que el stock "
                "puede variar, siempre se debe confirmar la disponibilidad antes "
                "de comprometer una venta."
            ),
        ],
        estilos,
    )

    agregar_seccion(
        elementos,
        "3. Recepción de pedidos",
        [
            (
                "Al recibir un pedido, el colaborador debe registrar el nombre del "
                "cliente, un medio de contacto, los productos solicitados, sus "
                "cantidades y la modalidad de entrega o retiro."
            ),
            (
                "Antes de confirmar el pedido se debe revisar la disponibilidad de "
                "los productos y calcular el valor total. La confirmación debe "
                "indicar claramente los productos, las cantidades, el monto total "
                "y la fecha estimada de entrega o retiro."
            ),
            (
                "Los pedidos deben realizarse idealmente con al menos "
                "<b>24 horas de anticipación</b>. Los pedidos urgentes pueden ser "
                "aceptados solamente si existe disponibilidad suficiente."
            ),
        ],
        estilos,
    )

    agregar_seccion(
        elementos,
        "4. Medios de pago",
        [
            (
                "Chancho en Misa acepta pagos mediante <b>transferencia bancaria</b> "
                "y <b>efectivo</b>. En caso de transferencia, el pedido se considera "
                "pagado cuando el abono ha sido verificado."
            ),
            (
                "El colaborador no debe incluir claves, contraseñas ni datos "
                "bancarios sensibles en mensajes públicos o documentos compartidos."
            ),
        ],
        estilos,
    )

    agregar_seccion(
        elementos,
        "5. Preparación de pedidos",
        [
            (
                "Antes de preparar un pedido, se deben verificar nuevamente los "
                "productos, cantidades y presentación solicitada."
            ),
            (
                "Los productos deben estar limpios, correctamente cerrados y sin "
                "daños visibles. Los quesos deben mantenerse refrigerados durante "
                "la preparación. Los huevos deben manipularse cuidadosamente para "
                "evitar golpes y quiebres."
            ),
            (
                "Cada pedido debe revisarse antes de entregarlo. La revisión debe "
                "confirmar que el contenido coincide con lo solicitado por el "
                "cliente."
            ),
        ],
        estilos,
    )

    elementos.append(PageBreak())

    agregar_seccion(
        elementos,
        "6. Conservación de productos",
        [
            (
                "<b>Quesos:</b> deben conservarse refrigerados, idealmente entre "
                "2 y 5 grados Celsius. No deben permanecer expuestos al sol ni "
                "cerca de fuentes de calor."
            ),
            (
                "<b>Huevos:</b> deben conservarse en un lugar fresco, seco y limpio, "
                "evitando cambios bruscos de temperatura. Deben mantenerse "
                "protegidos de golpes y productos con olores fuertes."
            ),
            (
                "<b>Miel:</b> debe mantenerse a temperatura ambiente, en un lugar "
                "seco, con el frasco bien cerrado y sin exposición directa al sol. "
                "La cristalización de la miel es un proceso natural y no significa "
                "que el producto esté en mal estado."
            ),
        ],
        estilos,
    )

    agregar_seccion(
        elementos,
        "7. Entregas y retiros",
        [
            (
                "Los pedidos pueden entregarse mediante despacho previamente "
                "coordinado o ser retirados en el punto acordado con el cliente."
            ),
            (
                "La fecha, horario y costo de un despacho deben confirmarse antes "
                "de cerrar el pedido. El costo puede depender del sector y de la "
                "cantidad de productos solicitados."
            ),
            (
                "Al entregar el pedido se recomienda solicitar al cliente que "
                "revise los productos, especialmente la cantidad de huevos y el "
                "estado exterior de los envases."
            ),
        ],
        estilos,
    )

    agregar_seccion(
        elementos,
        "8. Cambios, devoluciones y productos dañados",
        [
            (
                "Si un producto llega dañado, incompleto o distinto de lo solicitado, "
                "el cliente debe informar el problema dentro de las primeras "
                "<b>24 horas desde la recepción</b>."
            ),
            (
                "El cliente debe indicar su nombre, el producto afectado y una "
                "descripción del problema. Cuando corresponda, se puede solicitar "
                "una fotografía que permita revisar la situación."
            ),
            (
                "Después de verificar el caso, Chancho en Misa podrá ofrecer el "
                "reemplazo del producto, la reposición de la unidad faltante o la "
                "devolución del monto correspondiente."
            ),
            (
                "No se aceptan devoluciones por cambio de opinión cuando el producto "
                "fue entregado correctamente y se encuentra en buen estado, debido "
                "a la naturaleza alimentaria de los productos."
            ),
        ],
        estilos,
    )

    agregar_seccion(
        elementos,
        "9. Atención de consultas y reclamos",
        [
            (
                "Las consultas deben responderse de forma clara, respetuosa y sin "
                "prometer productos o fechas que todavía no hayan sido confirmados."
            ),
            (
                "Cuando un colaborador no tenga información suficiente, debe "
                "consultar a la persona responsable del negocio antes de entregar "
                "una respuesta definitiva."
            ),
            (
                "Todo reclamo debe registrar al menos el nombre del cliente, fecha, "
                "producto involucrado, descripción del problema y solución acordada."
            ),
        ],
        estilos,
    )

    agregar_seccion(
        elementos,
        "10. Preguntas frecuentes",
        [
            (
                "<b>¿Qué productos necesitan refrigeración?</b><br/>"
                "Los quesos artesanales deben mantenerse refrigerados."
            ),
            (
                "<b>¿La miel cristalizada está dañada?</b><br/>"
                "No. La cristalización es un proceso natural de la miel."
            ),
            (
                "<b>¿Se puede retirar un pedido?</b><br/>"
                "Sí. El retiro debe coordinarse previamente con el cliente."
            ),
            (
                "<b>¿Con cuánta anticipación debe realizarse un pedido?</b><br/>"
                "Idealmente con al menos 24 horas de anticipación."
            ),
            (
                "<b>¿Qué ocurre si un producto llega dañado?</b><br/>"
                "El cliente debe informar el problema dentro de las primeras "
                "24 horas para que el caso sea revisado."
            ),
        ],
        estilos,
    )

    agregar_seccion(
        elementos,
        "11. Uso del agente inteligente",
        [
            (
                "El agente inteligente de Chancho en Misa responde consultas "
                "utilizando este manual y el catálogo de productos como fuentes."
            ),
            (
                "Si la respuesta no está respaldada por estos documentos, el agente "
                "debe indicar que no dispone de información suficiente. No debe "
                "inventar precios, productos, condiciones comerciales ni políticas."
            ),
        ],
        estilos,
    )

    elementos.append(Spacer(1, 0.5 * cm))
    elementos.append(
        Paragraph(
            "Nota: los precios, cantidades y políticas de este documento son datos "
            "de demostración y pueden reemplazarse por información real del negocio.",
            estilos["nota"],
        )
    )

    tabla_datos = [
        ["Documento", "Manual operativo"],
        ["Empresa", "Chancho en Misa"],
        ["Versión", "1.0"],
        ["Uso", "Prototipo educativo de agente RAG"],
    ]

    tabla = Table(tabla_datos, colWidths=[4 * cm, 10 * cm])
    tabla.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F1E4D7")),
                ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#333333")),
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#C9B39F")),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )

    elementos.append(Spacer(1, 0.8 * cm))
    elementos.append(tabla)

    documento.build(elementos)

    print(f"PDF creado correctamente: {PDF_PATH}")


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    crear_catalogo_csv()
    crear_manual_pdf()

    print()
    print("Documentación generada correctamente.")
    print("Archivos disponibles:")
    print(f" - {CSV_PATH.name}")
    print(f" - {PDF_PATH.name}")


if __name__ == "__main__":
    main()