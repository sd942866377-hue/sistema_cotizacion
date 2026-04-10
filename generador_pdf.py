import os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm

MARGIN = 1.2 * cm
PAGE_WIDTH, PAGE_HEIGHT = A4

def generar_cotizacion_pdf():
    # 1. Crear documento
    doc = SimpleDocTemplate(
        "Cotizacion_Prosegur.pdf",
        pagesize=A4,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=MARGIN,
        bottomMargin=MARGIN
    )

    # Variables de colores corporativos y auxiliares
    PROSEGUR_YELLOW = colors.HexColor("#FFD700")
    PROSEGUR_BLACK = colors.HexColor("#1A1A1A")
    AMOUNT_GREEN = colors.HexColor("#008000")
    LIGHT_YELLOW = colors.HexColor("#FFFACD")

    elements = []
    
    # Estilos bases
    p_base = ParagraphStyle('Base', fontName='Helvetica', fontSize=9, leading=10)
    p_white = ParagraphStyle('White', fontName='Helvetica-Bold', fontSize=9, leading=10, textColor=colors.white)
    p_header_dark = ParagraphStyle('HeadDark', fontName='Helvetica-Bold', fontSize=9, leading=10, textColor=PROSEGUR_BLACK, alignment=1)

    # Función auxiliar para reducir el Spacer al máximo (0.10 cm)
    def space():
        return Spacer(1, 0.10 * cm)

    # --- 1. ENCABEZADO ---
    # Logo (si no existe archivo usa texto alternativo en formato bold)
    try:
        if os.path.exists('Logo1.png'):
            logo = Image('Logo1.png', width=5*cm, height=1.5*cm) 
        elif os.path.exists('Logo.jpg'):
            logo = Image('Logo.jpg', width=5*cm, height=1.5*cm)
        else:
            logo = Paragraph("<b>[ IMAGEN LOGO PROSEGUR ]</b>", ParagraphStyle('L', fontName='Helvetica-Bold', fontSize=14))
    except:
        logo = Paragraph("<b>PROSEGUR</b>", ParagraphStyle('L', fontName='Helvetica-Bold', fontSize=14))

    # Recuadro de Info en amarillo
    info_text = "<b>N°:</b> COT-25983<br/><b>Fecha:</b> 06/04/2026<br/><b>Validez:</b> 7 Días"
    p_info = Paragraph(info_text, p_base)
    
    info_table = Table([[p_info]], colWidths=[4.5*cm])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PROSEGUR_YELLOW),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('ROUNDEDCORNERS', (0,0), (-1,-1), [6, 6, 6, 6]),
    ]))

    header_layout = Table([[logo, info_table]], colWidths=[PAGE_WIDTH - 2*MARGIN - 4.6*cm, 4.6*cm])
    header_layout.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,0), (1,0), 'RIGHT')
    ]))
    elements.append(header_layout)
    elements.append(space())

    # Franja negra
    title_t = Table([[Paragraph("<b>COTIZACIÓN DE SERVICIOS DE SEGURIDAD</b>", p_white)]], colWidths=[PAGE_WIDTH - 2*MARGIN])
    title_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PROSEGUR_BLACK),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    elements.append(title_t)
    elements.append(space())

    # --- 2. DATOS DEL CLIENTE ---
    client_data = [
        [Paragraph("<b>Empresa:</b>", p_white), Paragraph("Corporación ABC", p_base), Paragraph("<b>RUC:</b>", p_white), Paragraph("20123456789", p_base)],
        [Paragraph("<b>Celular:</b>", p_white), Paragraph("999 888 777", p_base), Paragraph("<b>Distrito:</b>", p_white), Paragraph("Miraflores", p_base)]
    ]
    client_t = Table(client_data, colWidths=[2.5*cm, 6.5*cm, 2.5*cm, 6.5*cm])
    client_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,-1), PROSEGUR_BLACK),
        ('BACKGROUND', (2,0), (2,-1), PROSEGUR_BLACK),
        ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(client_t)
    elements.append(space())

    # --- 3. KIT DE SEGURIDAD ---
    tipo_kit = "HOGAR" # Cambiar a "NEGOCIO" para generar la otra versión
    titulo_kit_str = f"<b>KIT DE SEGURIDAD PARA {tipo_kit}</b>"

    kit_header1 = Paragraph("<b>Cantidad</b>", p_header_dark)
    kit_header2 = Paragraph(titulo_kit_str, ParagraphStyle('H2', fontName='Helvetica-Bold', fontSize=9, textColor=PROSEGUR_BLACK))

    if tipo_kit == "HOGAR":
        kit_items = [
            ["02", Paragraph("PLACAS disuasorias", p_base)],
            ["01", Paragraph("PANEL CENTRAL", p_base)],
            ["01", Paragraph("TECLADO", p_base)],
            ["02", Paragraph("LLAVES INTELIGENTE", p_base)],
            ["01", Paragraph("BOTÓN DE PÁNICO (04 BOTONES)", p_base)],
            ["02", Paragraph("PIR interior (sensores)", p_base)],
            ["01", Paragraph("MG interior (puerta / ventana)", p_base)]
        ]
    else:
        kit_items = [
            ["02", Paragraph("PLACAS disuasorias", p_base)],
            ["01", Paragraph("PANEL CENTRAL", p_base)],
            ["01", Paragraph("TECLADO", p_base)],
            ["02", Paragraph("LLAVES INTELIGENTE", p_base)],
            ["01", Paragraph("BOTÓN DE PÁNICO (04 BOTONES)", p_base)],
            ["02", Paragraph("PIR interior (sensores)", p_base)]
        ]

    kit_data = [[kit_header1, kit_header2]] + kit_items
    kit_t = Table(kit_data, colWidths=[2.5*cm, PAGE_WIDTH - 2*MARGIN - 2.5*cm])
    kit_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,-1), PROSEGUR_YELLOW), # Columna cantidad en amarillo
        ('BACKGROUND', (1,0), (1,0), colors.lightgrey), # Header descripcion en gris sutil
        ('GRID', (0,0), (-1,-1), 0.5, colors.black),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(kit_t)
    elements.append(space())

    # --- 4. PLANES DE PAGO ---
    def make_payment_table(title, line1, line2, amt1, amt2):
        p_amt1 = Paragraph(f"<b><font color='{AMOUNT_GREEN}'>{amt1}</font></b>", p_base)
        p_amt2 = Paragraph(f"<b><font color='{AMOUNT_GREEN}'>{amt2}</font></b>", p_base)
        data = [
            [Paragraph(f"<b>{title}</b>", p_header_dark), ""],
            [Paragraph(line1, p_base), p_amt1],
            [Paragraph(line2, p_base), p_amt2]
        ]
        t = Table(data, colWidths=[6.5*cm, 2.5*cm])
        t.setStyle(TableStyle([
            ('SPAN', (0,0), (1,0)),
            ('BACKGROUND', (0,0), (1,0), PROSEGUR_YELLOW),
            ('BACKGROUND', (0,1), (1,1), LIGHT_YELLOW), # Fila descuento fondo amarillo claro
            ('GRID', (0,0), (-1,-1), 0.5, PROSEGUR_BLACK),
            ('ALIGN', (1,1), (1,-1), 'RIGHT'),
            ('TOPPADDING', (0,0), (-1,-1), 2),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2),
            ('LEFTPADDING', (0,0), (-1,-1), 5),
            ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ]))
        return t

    tc_table = make_payment_table("Tarjeta de Crédito (TC)", "Meses 1-4: (199 x 0.80) - 20", "Desde mes 5:", "S/ 139.20", "S/ 179.00")
    td_table = make_payment_table("Tarjeta de Débito (TD)", "Meses 1-4: 199 x 0.80", "Desde mes 5:", "S/ 159.20", "S/ 199.00")

    pay_layout = Table([[tc_table, Spacer(0.5*cm, 1), td_table]], colWidths=[9.0*cm, 0.5*cm, 9.0*cm])
    pay_layout.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    elements.append(pay_layout)
    elements.append(space())

    # --- 5. RESUMEN COMPARATIVO ---
    headers = [Paragraph(f"<b>{x}</b>", p_base) for x in ["Modalidad", "Instalación", "Meses 1-4", "Desde mes 5", "Permanencia"]]
    summary_data = [
        headers,
        [Paragraph("Tarjeta de Crédito", p_base), Paragraph("S/ 0.00", p_base), Paragraph("S/ 139.20", p_base), Paragraph("S/ 179.00", p_base), Paragraph("12 meses", p_base)],
        [Paragraph("Tarjeta de Débito", p_base), Paragraph("S/ 0.00", p_base), Paragraph("S/ 159.20", p_base), Paragraph("S/ 199.00", p_base), Paragraph("12 meses", p_base)]
    ]
    w = (PAGE_WIDTH - 2*MARGIN) / 5.0
    summary_t = Table(summary_data, colWidths=[w]*5)
    summary_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PROSEGUR_YELLOW),
        ('GRID', (0,0), (-1,-1), 0.5, PROSEGUR_BLACK),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(summary_t)
    elements.append(space())

    # --- 6. SEGURO MAPFRE ---
    mapfre_data = [
        [Paragraph("<b>Seguro Mapfre Incluido (Beneficios)</b>", p_header_dark), ""],
        [Paragraph("<b>Cobertura Robo</b>", p_base), Paragraph("Hasta S/ 7000", p_base)],
        [Paragraph("<b>Cobertura Daños</b>", p_base), Paragraph("Hasta S/ 10000", p_base)],
        [Paragraph("<b>Hogar</b>", p_base), Paragraph("Gasfitería, electricidad, vidriería, cerrajería", p_base)],
        [Paragraph("<b>Condición</b>", p_base), Paragraph("Renovación anual S/ 300 c/u", p_base)]
    ]
    mapfre_t = Table(mapfre_data, colWidths=[4*cm, PAGE_WIDTH - 2*MARGIN - 4*cm])
    mapfre_t.setStyle(TableStyle([
        ('SPAN', (0,0), (1,0)),
        ('BACKGROUND', (0,0), (1,0), PROSEGUR_YELLOW),
        ('GRID', (0,0), (-1,-1), 0.5, PROSEGUR_BLACK),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))

    # --- 7. PIE DE PÁGINA (LEGAL) ---
    p_foot = ParagraphStyle('Foot', fontName='Helvetica', fontSize=7, leading=8, textColor=colors.white)
    footer_text = "Todos los precios expuestos en esta cotización están sujetos a evaluación de factibilidad técnica y aprobación crediticia. Las tarifas no incluyen potenciales cargos de instalación o mantenimiento de cableados ocultos. La presente oferta y tarifas son válidas exclusivamente por el periodo señalado en el documento. Este contenido es estrictamente confidencial."
    footer_t = Table([[Paragraph(footer_text, p_foot)]], colWidths=[PAGE_WIDTH - 2*MARGIN])
    footer_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PROSEGUR_BLACK),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))

    # Envolvemos seguro y footer para asegurar que salgan juntos al fondo sin corte de página
    final_block = KeepTogether([mapfre_t, Spacer(1, 0.2*cm), footer_t])
    elements.append(final_block)

    # Compilar doc
    doc.build(elements)
    print("PDF 'Cotizacion_Prosegur.pdf' creado exitosamente.")

if __name__ == "__main__":
    generar_cotizacion_pdf()
