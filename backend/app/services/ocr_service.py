import pytesseract
from PIL import Image
import re
from datetime import datetime
from typing import List, Optional
import os
from app.schemas import OCRResult, OCRExtractedData

# Configure Tesseract path (adjust for your system)
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

class OCRService:
    def __init__(self):
        self.medicine_patterns = {
            'medicine_name': r'([A-Z][A-Za-z\s]+(?:TABLET|CAPSULE|SYRUP|INJECTION|CREAM|OINTMENT)?)',
            'batch_no': r'BATCH[:\s]*([A-Z0-9]+)',
            'quantity': r'QTY[:\s]*(\d+)',
            'mrp': r'MRP[:\s]*Rs?[.\s]*(\d+(?:\.\d{2})?)',
            'expiry': r'EXP[:\s]*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            'manufacturer': r'MFG[:\s]*([A-Z][A-Za-z\s&]+)',
            'cost_price': r'RATE[:\s]*Rs?[.\s]*(\d+(?:\.\d{2})?)'
        }
    
    def extract_text_from_image(self, image_path: str) -> str:
        """Extract text from image using OCR"""
        try:
            image = Image.open(image_path)
            # Preprocess image for better OCR accuracy
            image = image.convert('L')  # Convert to grayscale
            text = pytesseract.image_to_string(image, config='--psm 6')
            return text
        except Exception as e:
            raise Exception(f"OCR extraction failed: {str(e)}")
    
    def parse_wholesaler_bill(self, image_path: str) -> OCRExtractedData:
        """Parse wholesaler bill and extract medicine data"""
        try:
            extracted_text = self.extract_text_from_image(image_path)
            return self._parse_extracted_text(extracted_text)
        except Exception as e:
            raise Exception(f"Bill parsing failed: {str(e)}")
    
    def _parse_extracted_text(self, text: str) -> OCRExtractedData:
        """Parse extracted text and structure medicine data"""
        lines = text.split('\n')
        medicines = []
        bill_info = self._extract_bill_info(text)
        
        current_medicine = {}
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Try to extract medicine information from each line
            medicine_data = self._extract_medicine_from_line(line)
            if medicine_data:
                if current_medicine:
                    medicines.append(OCRResult(**current_medicine))
                current_medicine = medicine_data
            else:
                # Try to update current medicine with additional info
                self._update_medicine_data(current_medicine, line)
        
        # Add the last medicine if exists
        if current_medicine and self._is_complete_medicine(current_medicine):
            medicines.append(OCRResult(**current_medicine))
        
        return OCRExtractedData(
            medicines=medicines,
            **bill_info
        )
    
    def _extract_bill_info(self, text: str) -> dict:
        """Extract general bill information"""
        bill_info = {}
        
        # Extract bill number
        bill_match = re.search(r'BILL[:\s]*([A-Z0-9/-]+)', text, re.IGNORECASE)
        if bill_match:
            bill_info['bill_no'] = bill_match.group(1)
        
        # Extract wholesaler name (usually at the top)
        lines = text.split('\n')[:5]  # Check first 5 lines
        for line in lines:
            if any(word in line.upper() for word in ['PHARMA', 'MEDICAL', 'DISTRIBUTOR', 'WHOLESALE']):
                bill_info['wholesaler_name'] = line.strip()
                break
        
        # Extract date
        date_match = re.search(r'DATE[:\s]*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})', text, re.IGNORECASE)
        if date_match:
            try:
                date_str = date_match.group(1)
                # Parse date (handle different formats)
                for fmt in ['%d/%m/%Y', '%d-%m-%Y', '%d/%m/%y', '%d-%m-%y']:
                    try:
                        bill_info['purchase_date'] = datetime.strptime(date_str, fmt).date()
                        break
                    except ValueError:
                        continue
            except:
                pass
        
        return bill_info
    
    def _extract_medicine_from_line(self, line: str) -> Optional[dict]:
        """Extract medicine information from a single line"""
        # This is a simplified extraction - real implementation would be more sophisticated
        medicine_data = {}
        
        # Check if line contains medicine name pattern
        if re.search(r'[A-Z][A-Za-z\s]+(TABLET|CAPSULE|SYRUP|INJECTION)', line, re.IGNORECASE):
            parts = line.split()
            medicine_data['medicine_name'] = ' '.join(parts[:2])  # First two words as medicine name
            
            # Extract numbers from the line (quantity, prices)
            numbers = re.findall(r'\d+(?:\.\d{2})?', line)
            if len(numbers) >= 3:
                medicine_data['quantity'] = int(float(numbers[0]))
                medicine_data['cost_price_without_tax'] = float(numbers[1])
                medicine_data['mrp'] = float(numbers[2])
                medicine_data['cost_price_with_tax'] = float(numbers[1]) * 1.18  # Assume 18% GST
            
            # Default values
            medicine_data['batch_no'] = 'BATCH001'  # Placeholder
            medicine_data['expiry_date'] = datetime.now().date()  # Placeholder
            
        return medicine_data if medicine_data else None
    
    def _update_medicine_data(self, current_medicine: dict, line: str):
        """Update current medicine data with additional information from line"""
        for field, pattern in self.medicine_patterns.items():
            match = re.search(pattern, line, re.IGNORECASE)
            if match and field not in current_medicine:
                value = match.group(1)
                if field == 'quantity':
                    current_medicine[field] = int(value)
                elif field in ['mrp', 'cost_price']:
                    current_medicine[field] = float(value)
                elif field == 'expiry':
                    try:
                        # Parse expiry date
                        for fmt in ['%d/%m/%Y', '%d-%m-%Y', '%d/%m/%y', '%d-%m-%y']:
                            try:
                                current_medicine['expiry_date'] = datetime.strptime(value, fmt).date()
                                break
                            except ValueError:
                                continue
                    except:
                        pass
                else:
                    current_medicine[field] = value.strip()
    
    def _is_complete_medicine(self, medicine: dict) -> bool:
        """Check if medicine data is complete enough to create a record"""
        required_fields = ['medicine_name', 'quantity', 'mrp']
        return all(field in medicine for field in required_fields)

# Create a global instance
ocr_service = OCRService()