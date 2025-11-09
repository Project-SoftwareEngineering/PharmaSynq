#!/usr/bin/env python3
"""
Demo Prescription Generator for PharmaSynq
Creates a sample prescription with Glycomet, Amoxil, and Crocin
"""

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.units import inch
from reportlab.lib import colors
from datetime import datetime, timedelta
import os

def create_demo_prescription():
    """Create a demo prescription with the specified medicines"""
    
    # Create filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"Demo_Prescription_{timestamp}.pdf"
    
    # Create the PDF document
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=0.5*inch,
        leftMargin=0.5*inch,
        topMargin=0.5*inch,
        bottomMargin=0.5*inch
    )
    
    elements = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    header_style = ParagraphStyle(
        'HeaderStyle',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=12,
        alignment=TA_CENTER,
        textColor=colors.darkblue,
        fontName='Helvetica-Bold'
    )
    
    clinic_style = ParagraphStyle(
        'ClinicStyle',
        parent=styles['Normal'],
        fontSize=12,
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=10,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    normal_style = styles['Normal']
    
    # Clinic Header
    elements.append(Paragraph("Dr. Rajesh Kumar", header_style))
    elements.append(Paragraph("MBBS, MD (Internal Medicine)", clinic_style))
    elements.append(Paragraph("City Medical Center", clinic_style))
    elements.append(Paragraph("456 Health Street, Mumbai - 400001", clinic_style))
    elements.append(Paragraph("Phone: +91-22-1234-5678 | Email: dr.rajesh@citymedical.com", clinic_style))
    elements.append(Paragraph("Registration No: MH-12345", clinic_style))
    elements.append(Spacer(1, 20))
    
    # Prescription Header
    elements.append(Paragraph("MEDICAL PRESCRIPTION", title_style))
    elements.append(Spacer(1, 15))
    
    # Patient Information Table
    current_date = datetime.now()
    patient_data = [
        ["Patient Name:", "Mr. Amit Sharma", "", "Date:", current_date.strftime("%d-%m-%Y")],
        ["Age:", "45 Years", "", "Time:", current_date.strftime("%I:%M %p")],
        ["Gender:", "Male", "", "Prescription No:", f"RX-{current_date.strftime('%Y%m%d')}-001"],
        ["Address:", "789 Residential Complex, Andheri West, Mumbai - 400053", "", "", ""]
    ]
    
    patient_table = Table(patient_data, colWidths=[1*inch, 2*inch, 0.3*inch, 0.8*inch, 1.2*inch])
    patient_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),  # First column bold
        ('FONTNAME', (3, 0), (3, -1), 'Helvetica-Bold'),  # Fourth column bold
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    
    elements.append(patient_table)
    elements.append(Spacer(1, 20))
    
    # Chief Complaint
    elements.append(Paragraph("<b>Chief Complaint:</b>", normal_style))
    elements.append(Paragraph("Patient presents with diabetes management follow-up, mild fever, and headache.", normal_style))
    elements.append(Spacer(1, 15))
    
    # Diagnosis
    elements.append(Paragraph("<b>Diagnosis:</b>", normal_style))
    elements.append(Paragraph("1. Type 2 Diabetes Mellitus (controlled)", normal_style))
    elements.append(Paragraph("2. Mild upper respiratory tract infection", normal_style))
    elements.append(Paragraph("3. Tension headache", normal_style))
    elements.append(Spacer(1, 20))
    
    # Prescription Header
    elements.append(Paragraph("<b>Rx (PRESCRIPTION):</b>", title_style))
    elements.append(Spacer(1, 10))
    
    # Medicine Table Header
    prescription_data = [
        ["S.No", "Medicine Name", "Generic Name", "Dosage", "Frequency", "Duration", "Instructions"]
    ]
    
    # Medicine entries with the requested medicines
    medicines = [
        {
            "sno": "1",
            "medicine": "Glycomet 500mg Tablet",
            "generic": "Metformin HCl",
            "dosage": "500mg",
            "frequency": "Twice daily",
            "duration": "30 days",
            "instructions": "Take after meals with water"
        },
        {
            "sno": "2", 
            "medicine": "Amoxil 250mg Capsule",
            "generic": "Amoxicillin",
            "dosage": "250mg",
            "frequency": "Three times daily",
            "duration": "7 days",
            "instructions": "Take before meals, complete full course"
        },
        {
            "sno": "3",
            "medicine": "Crocin 500mg Tablet", 
            "generic": "Paracetamol",
            "dosage": "500mg",
            "frequency": "As needed (max 4 times/day)",
            "duration": "5 days",
            "instructions": "Take for fever/headache only"
        }
    ]
    
    # Add medicine data to table
    for med in medicines:
        prescription_data.append([
            med["sno"],
            med["medicine"],
            med["generic"], 
            med["dosage"],
            med["frequency"],
            med["duration"],
            med["instructions"]
        ])
    
    # Create prescription table
    prescription_table = Table(
        prescription_data, 
        colWidths=[0.4*inch, 1.8*inch, 1.2*inch, 0.7*inch, 1.2*inch, 0.7*inch, 1.8*inch]
    )
    
    prescription_table.setStyle(TableStyle([
        # Header row styling
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
        # Data rows styling
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        
        # Alternating row colors
        ('BACKGROUND', (0, 1), (-1, 1), colors.white),
        ('BACKGROUND', (0, 2), (-1, 2), colors.beige),
        ('BACKGROUND', (0, 3), (-1, 3), colors.white),
    ]))
    
    elements.append(prescription_table)
    elements.append(Spacer(1, 20))
    
    # General Instructions
    elements.append(Paragraph("<b>General Instructions:</b>", normal_style))
    instructions = [
        "• Take medications as prescribed",
        "• Monitor blood glucose levels daily",
        "• Complete the antibiotic course even if symptoms improve",
        "• Avoid alcohol while taking medications",
        "• Return for follow-up after 15 days",
        "• Contact immediately if any adverse reactions occur"
    ]
    
    for instruction in instructions:
        elements.append(Paragraph(instruction, normal_style))
    
    elements.append(Spacer(1, 30))
    
    # Doctor's signature
    signature_data = [
        ["", "", ""],
        ["Follow-up Date: " + (current_date + timedelta(days=15)).strftime("%d-%m-%Y"), "", "Dr. Rajesh Kumar"],
        ["", "", "Signature & Seal"]
    ]
    
    signature_table = Table(signature_data, colWidths=[2.5*inch, 1*inch, 2.5*inch])
    signature_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('FONTNAME', (2, 1), (2, 2), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (2, 0), (2, -1), 'RIGHT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    
    elements.append(signature_table)
    
    # Footer
    elements.append(Spacer(1, 20))
    footer_style = ParagraphStyle(
        'FooterStyle',
        parent=styles['Normal'],
        fontSize=8,
        alignment=TA_CENTER,
        textColor=colors.grey
    )
    
    elements.append(Paragraph("This is a computer-generated prescription. Valid for 30 days from date of issue.", footer_style))
    
    # Build PDF
    try:
        doc.build(elements)
        print(f"✅ Demo prescription created successfully: {filename}")
        print(f"\n📋 Prescription Details:")
        print(f"   Patient: Mr. Amit Sharma")
        print(f"   Doctor: Dr. Rajesh Kumar")
        print(f"   Date: {current_date.strftime('%d-%m-%Y')}")
        print(f"\n💊 Prescribed Medicines:")
        for i, med in enumerate(medicines, 1):
            print(f"   {i}. {med['medicine']} ({med['generic']}) - {med['frequency']}")
        
        return filename
        
    except Exception as e:
        print(f"❌ Error creating prescription: {str(e)}")
        return None

if __name__ == "__main__":
    print("🏥 PharmaSynq Demo Prescription Generator")
    print("=========================================")
    
    # Create the demo prescription
    prescription_file = create_demo_prescription()
    
    if prescription_file:
        print(f"\n🎯 Demo prescription saved as: {prescription_file}")
        print(f"📁 Location: {os.path.abspath(prescription_file)}")
        print(f"\n📝 This prescription contains the requested medicines:")
        print(f"   • Glycomet (for diabetes management)")
        print(f"   • Amoxil (antibiotic for infection)")
        print(f"   • Crocin (for fever and headache)")
        print(f"\n🔬 The prescription is ready for testing with PharmaSynq!")
    else:
        print("\n❌ Failed to create demo prescription")