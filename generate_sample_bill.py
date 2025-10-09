#!/usr/bin/env python3
"""
Generate a sample wholesaler bill PDF with Rx_Req column
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from datetime import datetime
import os

def create_wholesaler_bill():
    # Set up the document
    filename = "Sample_Wholesaler_Bill_with_RxReq.pdf"
    doc = SimpleDocTemplate(filename, pagesize=A4, topMargin=0.5*inch)
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Get styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=30,
        alignment=TA_CENTER,
        textColor=colors.darkblue
    )
    
    header_style = ParagraphStyle(
        'Header',
        parent=styles['Normal'],
        fontSize=12,
        alignment=TA_CENTER,
        spaceAfter=10
    )
    
    normal_style = ParagraphStyle(
        'Normal',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=6
    )
    
    # Title
    title = Paragraph("WHOLESALER INVOICE", title_style)
    elements.append(title)
    elements.append(Spacer(1, 20))
    
    # Wholesaler Information
    wholesaler_info = [
        ["MedSupply Distributors Pvt. Ltd."],
        ["123 Medical Complex, Sector 15"],
        ["New Delhi - 110001"],
        ["Phone: +91-11-2345-6789"],
        ["Email: orders@medsupply.com"],
        ["GST No: 07AABCM1234E1Z5"]
    ]
    
    wholesaler_table = Table(wholesaler_info, colWidths=[5*inch])
    wholesaler_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('SPACEAFTER', (0, 0), (-1, -1), 6),
    ]))
    
    elements.append(wholesaler_table)
    elements.append(Spacer(1, 20))
    
    # Invoice details and customer info
    invoice_data = [
        ["Invoice No: INV-2025-001234", "Date: 08-Oct-2025"],
        ["Bill To: PharmaSynq Medical Store", "Due Date: 22-Oct-2025"],
        ["456 Health Street, Mumbai - 400001", ""],
        ["Phone: +91-22-9876-5432", ""]
    ]
    
    invoice_table = Table(invoice_data, colWidths=[3*inch, 2*inch])
    invoice_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('SPACEAFTER', (0, 0), (-1, -1), 4),
    ]))
    
    elements.append(invoice_table)
    elements.append(Spacer(1, 30))
    
    # Medicine table header and data
    medicine_data = [
        # Header row
        ["S.No", "Medicine Name", "Salt Name", "Batch No", "Mfg", "Qty", "Expiry", "Rate", "Amount", "Rx Req"],
        # Data rows
        ["1", "Crocin 500mg Tab", "Paracetamol", "PCM2024001", "ABCPharma", "100", "Oct-2026", "0.50", "50.00", "No"],
        ["2", "Amoxil 250mg Cap", "Amoxicillin", "AMX2024002", "XYZPharma", "50", "Dec-2026", "2.00", "100.00", "Yes"],
        ["3", "Zyrtec 10mg Tab", "Cetirizine", "CET2024003", "MedCorp", "75", "Nov-2026", "1.20", "90.00", "No"],
        ["4", "Omez 20mg Cap", "Omeprazole", "OME2024004", "HealthPharma", "30", "Jan-2027", "3.50", "105.00", "Yes"],
        ["5", "Glycomet 500mg Tab", "Metformin", "MET2024005", "DiaCare", "60", "Mar-2027", "1.80", "108.00", "Yes"],
        ["6", "Lipitor 10mg Tab", "Atorvastatin", "ATO2024006", "CardioMed", "40", "Feb-2027", "4.00", "160.00", "Yes"],
        ["7", "Brufen 400mg Tab", "Ibuprofen", "IBU2024007", "PainRelief", "80", "May-2027", "1.25", "100.00", "No"],
        ["8", "Azithral 250mg Tab", "Azithromycin", "AZI2024008", "AntiMicro", "25", "Apr-2027", "5.20", "130.00", "Yes"],
    ]
    
    # Column widths (adjusted to fit A4 page)
    col_widths = [0.4*inch, 1.2*inch, 1.0*inch, 0.8*inch, 0.8*inch, 0.4*inch, 0.6*inch, 0.5*inch, 0.6*inch, 0.5*inch]
    
    medicine_table = Table(medicine_data, colWidths=col_widths)
    medicine_table.setStyle(TableStyle([
        # Header row styling
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        
        # Data rows styling
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.beige, colors.white]),
        
        # Grid lines
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        
        # Special styling for Rx_Req column
        ('TEXTCOLOR', (9, 1), (9, -1), colors.darkred),  # Rx_Req column in red for "Yes"
        ('FONTNAME', (9, 0), (9, -1), 'Helvetica-Bold'),  # Bold Rx_Req column
        
        # Align numbers to right
        ('ALIGN', (5, 1), (8, -1), 'RIGHT'),  # Qty, Rate, Amount columns
    ]))
    
    elements.append(medicine_table)
    elements.append(Spacer(1, 30))
    
    # Summary section
    summary_data = [
        ["Sub Total:", "₹743.00"],
        ["CGST (9%):", "₹66.87"],
        ["SGST (9%):", "₹66.87"],
        ["", ""],
        ["Total Amount:", "₹876.74"]
    ]
    
    summary_table = Table(summary_data, colWidths=[4*inch, 1*inch])
    summary_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, 3), 'Helvetica'),
        ('FONTNAME', (0, 4), (-1, 4), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('LINEBELOW', (0, 3), (-1, 3), 1, colors.black),
        ('SPACEAFTER', (0, 0), (-1, -1), 4),
    ]))
    
    elements.append(summary_table)
    elements.append(Spacer(1, 30))
    
    # Footer
    footer_text = """
    <para align=center>
    <b>Terms & Conditions:</b><br/>
    1. Payment due within 14 days of invoice date.<br/>
    2. Goods once sold will not be taken back.<br/>
    3. All disputes subject to Delhi jurisdiction.<br/>
    4. Prescription medicines marked as "Yes" in Rx Req column require valid prescription.<br/>
    </para>
    """
    
    footer = Paragraph(footer_text, normal_style)
    elements.append(footer)
    
    # Build PDF
    doc.build(elements)
    print(f"Sample wholesaler bill created: {filename}")
    return filename

if __name__ == "__main__":
    create_wholesaler_bill()