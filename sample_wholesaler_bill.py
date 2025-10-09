"""
Sample Wholesaler Bill Generator for PharmaSynq
This script creates a sample PDF wholesaler bill that can be used for testing OCR functionality
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from datetime import datetime, date
import os

def create_sample_wholesaler_bill():
    # Create the PDF file
    filename = "Sample_Wholesaler_Bill.pdf"
    doc = SimpleDocTemplate(filename, pagesize=A4)
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=30,
        alignment=1,  # Center alignment
        textColor=colors.darkblue
    )
    
    header_style = ParagraphStyle(
        'CustomHeader',
        parent=styles['Normal'],
        fontSize=12,
        spaceAfter=10,
        textColor=colors.black
    )
    
    # Title
    title = Paragraph("WHOLESALER INVOICE", title_style)
    elements.append(title)
    elements.append(Spacer(1, 20))
    
    # Wholesaler Details
    wholesaler_info = [
        ["<b>MedSupply Distributors Pvt. Ltd.</b>"],
        ["123 Medical Complex, Sector 15"],
        ["New Delhi - 110001"],
        ["Phone: +91-11-2345-6789"],
        ["Email: orders@medsupply.com"],
        ["GST No: 07AABCM1234E1Z5"]
    ]
    
    wholesaler_table = Table(wholesaler_info, colWidths=[4*inch])
    wholesaler_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]))
    elements.append(wholesaler_table)
    elements.append(Spacer(1, 20))
    
    # Bill Details
    bill_info = [
        ["Invoice No:", "INV-2025-001234", "Date:", "08-Oct-2025"],
        ["Bill To:", "PharmaSynq Medical Store", "Due Date:", "22-Oct-2025"],
        ["", "456 Health Street, Mumbai - 400001", "", ""],
        ["", "Phone: +91-22-9876-5432", "", ""]
    ]
    
    bill_table = Table(bill_info, colWidths=[1.2*inch, 2.3*inch, 1*inch, 1.5*inch])
    bill_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    elements.append(bill_table)
    elements.append(Spacer(1, 30))
    
    # Medicine Details Table
    medicine_data = [
        ["S.No", "Medicine Name", "Salt Name", "Batch No", "Mfg", "Qty", "Expiry", "Rate", "Amount"],
        ["1", "Crocin 500mg Tab", "Paracetamol", "PCM2024001", "ABC Pharma", "100", "Oct-2026", "₹0.50", "₹50.00"],
        ["2", "Amoxil 250mg Cap", "Amoxicillin", "AMX2024002", "XYZ Pharma", "50", "Dec-2026", "₹2.00", "₹100.00"],
        ["3", "Zyrtec 10mg Tab", "Cetirizine", "CET2024003", "MedCorp", "75", "Nov-2026", "₹1.20", "₹90.00"],
        ["4", "Omez 20mg Cap", "Omeprazole", "OME2024004", "HealthPharma", "30", "Jan-2027", "₹3.50", "₹105.00"],
        ["5", "Glycomet 500mg Tab", "Metformin", "MET2024005", "DiaCare", "60", "Mar-2027", "₹1.80", "₹108.00"],
        ["6", "Lipitor 10mg Tab", "Atorvastatin", "ATO2024006", "CardioMed", "40", "Feb-2027", "₹4.00", "₹160.00"]
    ]
    
    medicine_table = Table(medicine_data, colWidths=[0.4*inch, 1.6*inch, 1*inch, 0.9*inch, 0.7*inch, 0.4*inch, 0.7*inch, 0.6*inch, 0.7*inch])
    medicine_table.setStyle(TableStyle([
        # Header row
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
        # Data rows
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.beige, colors.white]),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        
        # Amount column alignment
        ('ALIGN', (-1, 1), (-1, -1), 'RIGHT'),
        ('ALIGN', (-2, 1), (-2, -1), 'RIGHT'),
    ]))
    elements.append(medicine_table)
    elements.append(Spacer(1, 20))
    
    # Total Section
    total_data = [
        ["", "", "Sub Total:", "₹613.00"],
        ["", "", "CGST (9%):", "₹55.17"],
        ["", "", "SGST (9%):", "₹55.17"],
        ["", "", "Total Amount:", "₹723.34"],
    ]
    
    total_table = Table(total_data, colWidths=[2*inch, 2*inch, 1.5*inch, 1.5*inch])
    total_table.setStyle(TableStyle([
        ('ALIGN', (2, 0), (-1, -1), 'RIGHT'),
        ('FONTNAME', (2, 0), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (2, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (2, 0), (-1, -1), 8),
        ('LINEABOVE', (2, -1), (-1, -1), 2, colors.black),
    ]))
    elements.append(total_table)
    elements.append(Spacer(1, 30))
    
    # Terms and Conditions
    terms = Paragraph("<b>Terms & Conditions:</b>", header_style)
    elements.append(terms)
    
    terms_list = [
        "1. Payment due within 14 days of invoice date",
        "2. All medicines are subject to expiry date verification",
        "3. Return policy: 7 days for unopened items only",
        "4. GST as applicable",
        "5. Subject to Delhi jurisdiction"
    ]
    
    for term in terms_list:
        elements.append(Paragraph(term, styles['Normal']))
    
    elements.append(Spacer(1, 20))
    
    # Footer
    footer = Paragraph(
        "<b>Authorized Signatory</b><br/>MedSupply Distributors Pvt. Ltd.<br/><br/>"
        "This is a computer generated invoice.",
        ParagraphStyle('Footer', parent=styles['Normal'], fontSize=10, alignment=1)
    )
    elements.append(footer)
    
    # Build PDF
    doc.build(elements)
    print(f"✅ Sample wholesaler bill created: {filename}")
    return filename

if __name__ == "__main__":
    # Install required package if not already installed
    try:
        from reportlab.lib.pagesizes import letter
    except ImportError:
        print("Installing reportlab...")
        import subprocess
        subprocess.check_call(["pip", "install", "reportlab"])
        from reportlab.lib.pagesizes import letter
    
    create_sample_wholesaler_bill()