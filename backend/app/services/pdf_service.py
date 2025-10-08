from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT
from reportlab.lib.units import inch
from reportlab.lib import colors
from datetime import datetime
import os
from typing import List
from app.schemas import Sale, SalesItem
from dotenv import load_dotenv

load_dotenv()

class PDFBillGenerator:
    def __init__(self):
        self.pharmacy_name = os.getenv("PHARMACY_NAME", "ABC Pharmacy")
        self.pharmacy_address = os.getenv("PHARMACY_ADDRESS", "123 Main Street, City, State - 123456")
        self.pharmacy_phone = os.getenv("PHARMACY_PHONE", "+1-234-567-8900")
        self.pharmacy_email = os.getenv("PHARMACY_EMAIL", "info@abcpharmacy.com")
        self.pharmacy_gst = os.getenv("PHARMACY_GST", "22AAAAA0000A1Z5")
        
        self.styles = getSampleStyleSheet()
        self.header_style = ParagraphStyle(
            'HeaderStyle',
            parent=self.styles['Heading1'],
            fontSize=16,
            spaceAfter=12,
            alignment=TA_CENTER,
            textColor=colors.darkblue
        )
        self.title_style = ParagraphStyle(
            'TitleStyle',
            parent=self.styles['Heading2'],
            fontSize=14,
            spaceAfter=10,
            alignment=TA_CENTER
        )
        self.normal_style = self.styles['Normal']
        self.right_align_style = ParagraphStyle(
            'RightAlign',
            parent=self.styles['Normal'],
            alignment=TA_RIGHT
        )
    
    def generate_bill(self, sale: Sale, output_path: str) -> str:
        """Generate PDF bill for a sale"""
        try:
            doc = SimpleDocTemplate(output_path, pagesize=A4)
            elements = []
            
            # Add pharmacy header
            elements.extend(self._create_header())
            
            # Add bill details
            elements.extend(self._create_bill_details(sale))
            
            # Add customer details
            elements.extend(self._create_customer_details(sale))
            
            # Add items table
            elements.extend(self._create_items_table(sale.sales_items))
            
            # Add totals
            elements.extend(self._create_totals_section(sale))
            
            # Add footer
            elements.extend(self._create_footer())
            
            doc.build(elements)
            return output_path
            
        except Exception as e:
            raise Exception(f"PDF generation failed: {str(e)}")
    
    def _create_header(self) -> List:
        """Create pharmacy header section"""
        elements = []
        
        # Pharmacy name
        elements.append(Paragraph(self.pharmacy_name, self.header_style))
        
        # Pharmacy details
        address_text = f"{self.pharmacy_address}<br/>Phone: {self.pharmacy_phone}<br/>Email: {self.pharmacy_email}<br/>GST No: {self.pharmacy_gst}"
        elements.append(Paragraph(address_text, self.normal_style))
        elements.append(Spacer(1, 0.2*inch))
        
        # Bill title
        elements.append(Paragraph("PHARMACY BILL", self.title_style))
        elements.append(Spacer(1, 0.1*inch))
        
        return elements
    
    def _create_bill_details(self, sale: Sale) -> List:
        """Create bill details section"""
        elements = []
        
        # Create table with bill details
        bill_data = [
            ['Invoice No:', sale.invoice_no, 'Date:', sale.sold_at.strftime("%d/%m/%Y %H:%M")],
            ['Pharmacist:', sale.sold_by_user.name if sale.sold_by_user else 'N/A', '', '']
        ]
        
        bill_table = Table(bill_data, colWidths=[1.5*inch, 2*inch, 1*inch, 1.5*inch])
        bill_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('ALIGN', (0, 0), (0, -1), 'LEFT'),
            ('ALIGN', (2, 0), (2, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ]))
        
        elements.append(bill_table)
        elements.append(Spacer(1, 0.2*inch))
        
        return elements
    
    def _create_customer_details(self, sale: Sale) -> List:
        """Create customer details section"""
        elements = []
        
        if sale.customer_name or sale.customer_phone:
            elements.append(Paragraph("Customer Details:", self.normal_style))
            
            customer_data = []
            if sale.customer_name:
                customer_data.append(['Name:', sale.customer_name])
            if sale.customer_phone:
                customer_data.append(['Phone:', sale.customer_phone])
            
            if customer_data:
                customer_table = Table(customer_data, colWidths=[1*inch, 3*inch])
                customer_table.setStyle(TableStyle([
                    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                    ('FONTSIZE', (0, 0), (-1, -1), 10),
                    ('ALIGN', (0, 0), (0, -1), 'LEFT'),
                ]))
                elements.append(customer_table)
                elements.append(Spacer(1, 0.2*inch))
        
        return elements
    
    def _create_items_table(self, items: List[SalesItem]) -> List:
        """Create items table"""
        elements = []
        
        # Table headers
        headers = ['S.No', 'Medicine Name', 'Batch', 'Qty', 'Rate', 'Discount%', 'Tax%', 'Amount']
        table_data = [headers]
        
        # Add items
        for idx, item in enumerate(items, 1):
            medicine_name = item.medicine.medicine_name if item.medicine else 'N/A'
            row = [
                str(idx),
                medicine_name,
                item.batch_no,
                str(item.quantity_sold),
                f"₹{item.selling_price_per_unit:.2f}",
                f"{item.discount_percentage:.1f}%",
                f"{item.tax_percentage:.1f}%",
                f"₹{item.subtotal:.2f}"
            ]
            table_data.append(row)
        
        # Create table
        items_table = Table(table_data, colWidths=[0.5*inch, 2*inch, 1*inch, 0.5*inch, 0.8*inch, 0.8*inch, 0.6*inch, 1*inch])
        
        # Style the table
        items_table.setStyle(TableStyle([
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
            ('ALIGN', (1, 1), (1, -1), 'LEFT'),  # Medicine name left aligned
            ('ALIGN', (3, 1), (-1, -1), 'RIGHT'),  # Numbers right aligned
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.beige, colors.white]),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        
        elements.append(items_table)
        elements.append(Spacer(1, 0.2*inch))
        
        return elements
    
    def _create_totals_section(self, sale: Sale) -> List:
        """Create totals section"""
        elements = []
        
        # Calculate totals
        subtotal = sale.total_before_tax
        discount = sale.discount_applied
        tax_amount = sale.total_after_tax - sale.total_before_tax
        final_total = sale.total_final_amount
        
        # Create totals table
        totals_data = [
            ['Subtotal:', f"₹{subtotal:.2f}"],
            ['Discount:', f"₹{discount:.2f}"],
            ['Tax Amount:', f"₹{tax_amount:.2f}"],
            ['', ''],  # Empty row for spacing
            ['Grand Total:', f"₹{final_total:.2f}"]
        ]
        
        totals_table = Table(totals_data, colWidths=[1.5*inch, 1.5*inch])
        totals_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -2), 'Helvetica'),
            ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('ALIGN', (0, 0), (0, -1), 'LEFT'),
            ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
            ('LINEBELOW', (0, -2), (-1, -2), 1, colors.black),
            ('LINEBELOW', (0, -1), (-1, -1), 2, colors.black),
        ]))
        
        # Right align the totals table
        elements.append(Spacer(1, 0.1*inch))
        elements.append(Table([[totals_table]], colWidths=[6*inch]))
        
        return elements
    
    def _create_footer(self) -> List:
        """Create footer section"""
        elements = []
        
        elements.append(Spacer(1, 0.3*inch))
        
        # Terms and conditions
        terms_text = """
        <b>Terms & Conditions:</b><br/>
        1. All medicines should be stored as per manufacturer's instructions.<br/>
        2. Please check expiry date before consumption.<br/>
        3. Prescription medicines dispensed as per valid prescription only.<br/>
        4. No return or exchange without valid reason.<br/>
        """
        elements.append(Paragraph(terms_text, self.normal_style))
        
        elements.append(Spacer(1, 0.2*inch))
        
        # Thank you message
        thank_you = Paragraph("Thank you for choosing our pharmacy!", self.title_style)
        elements.append(thank_you)
        
        return elements

# Create global instance
pdf_generator = PDFBillGenerator()