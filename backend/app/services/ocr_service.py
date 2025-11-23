import pytesseract
from PIL import Image
import re
from datetime import datetime, timedelta
from typing import List, Optional
import os
from app.schemas import OCRResult, OCRExtractedData
import json

# Configure Tesseract path (adjust for your system)
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Try to import PDF processing library
try:
    import pdf2image
    PDF_SUPPORT = True
except ImportError:
    PDF_SUPPORT = False

# Try to import Gemini AI
try:
    import google.generativeai as genai
    from dotenv import load_dotenv
    load_dotenv()
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    if GEMINI_API_KEY and GEMINI_API_KEY != 'your-gemini-api-key-here':
        genai.configure(api_key=GEMINI_API_KEY)
        GEMINI_AVAILABLE = True
    else:
        GEMINI_AVAILABLE = False
except ImportError:
    GEMINI_AVAILABLE = False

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
    
    def extract_with_gemini(self, file_path: str) -> Optional[dict]:
        """Use Gemini AI to extract data from wholesaler bill"""
        if not GEMINI_AVAILABLE:
            print("Gemini AI not available - API key not configured")
            return None
            
        try:
            # Initialize Gemini model with generation config (your working format)
            generation_config = {"temperature": 0.9, "top_p": 1, "top_k": 1, "max_output_tokens": 4096}
            model = genai.GenerativeModel("gemini-2.5-flash", generation_config=generation_config)
            
            # Open and prepare the image
            file_extension = os.path.splitext(file_path)[1].lower()
            
            if file_extension == '.pdf':
                # For PDF, try to convert or upload PDF directly to Gemini
                try:
                    if PDF_SUPPORT:
                        pages = pdf2image.convert_from_path(file_path)
                        if pages:
                            image = pages[0]
                        else:
                            # If pdf2image fails, upload PDF directly (Gemini supports PDFs)
                            import google.generativeai as genai_file
                            uploaded_file = genai_file.upload_file(file_path)
                            image = uploaded_file
                    else:
                        # Upload PDF directly to Gemini (it can read PDFs natively)
                        import google.generativeai as genai_file
                        uploaded_file = genai_file.upload_file(file_path)
                        image = uploaded_file
                except Exception as pdf_error:
                    print(f"PDF conversion error: {pdf_error}")
                    # Last resort: Upload PDF directly
                    try:
                        uploaded_file = genai.upload_file(file_path)
                        image = uploaded_file
                    except:
                        return None
            else:
                image = Image.open(file_path)
            
            # Create a detailed prompt for Gemini
            prompt = """
You are an expert at extracting structured data from wholesaler/pharmacy bills. Analyze this bill image and extract the following information in JSON format:

1. **Bill Information:**
   - bill_no: The invoice/bill number (e.g., "MPD/2024/0847", "APW/BLR/5632")
   - wholesaler_name: The company name supplying the medicines
   - purchase_date: Date in YYYY-MM-DD format

2. **Medicine List:** Extract ALL medicines from the table with these fields for each:
   - name: Medicine/product name
   - salt_composition: Salt/generic name or composition
   - batch_no: Batch number
   - mfg_date: Manufacturing date (MM/YY format)
   - exp_date: Expiry date (MM/YY format)
   - quantity: Quantity purchased (as integer)
   - cost_price: Unit price/rate per item (as decimal)
   - mrp: MRP if available (optional, as decimal)
   - rx_required: Boolean - Check if there is a checkmark (✓) or filled circle (●) or dot next to the medicine in the table. If YES, set to true. If NO checkmark/dot, set to false.

3. **Total Amount:** The final grand total amount

**IMPORTANT for rx_required field:**
- Look carefully at each medicine row in the table
- If you see a checkmark symbol (✓), filled circle (●), or any dot/marker next to the medicine name, set "rx_required": true
- If there is NO such symbol, set "rx_required": false
- The symbol usually indicates "prescription required"

Return ONLY valid JSON in this exact structure:
```json
{
  "bill_no": "string",
  "wholesaler_name": "string", 
  "purchase_date": "YYYY-MM-DD",
  "medicines": [
    {
      "name": "string",
      "salt_composition": "string",
      "batch_no": "string",
      "mfg_date": "MM/YY",
      "exp_date": "MM/YY",
      "quantity": integer,
      "cost_price": decimal,
      "mrp": decimal or null,
      "rx_required": boolean
    }
  ],
  "total_amount": decimal
}
```

Extract data accurately. If a field is not visible, use null. Ensure all dates are properly formatted.
"""
            
            # Generate content with the image
            response = model.generate_content([prompt, image])
            
            # Parse the response - get complete text
            response_text = response.text.strip()
            
            # Debug: print response length
            print(f"Gemini response length: {len(response_text)} characters")
            
            # Extract JSON from markdown code blocks if present
            if '```json' in response_text:
                json_start = response_text.find('```json') + 7
                json_end = response_text.rfind('```')  # Use rfind to get the last occurrence
                if json_end > json_start:
                    response_text = response_text[json_start:json_end].strip()
                else:
                    # No closing ```, just remove the opening
                    response_text = response_text[json_start:].strip()
            elif '```' in response_text:
                json_start = response_text.find('```') + 3
                json_end = response_text.rfind('```')
                if json_end > json_start:
                    response_text = response_text[json_start:json_end].strip()
                else:
                    # No closing ```, just remove the opening
                    response_text = response_text[json_start:].strip()
            
            # Remove "json" at the start if it exists (sometimes Gemini adds it)
            if response_text.startswith('json'):
                response_text = response_text[4:].strip()
            
            # Remove any leading/trailing whitespace or newlines
            response_text = response_text.strip()
            
            # Try to parse JSON
            try:
                extracted_data = json.loads(response_text)
            except json.JSONDecodeError as json_err:
                print(f"JSON Parse Error: {json_err}")
                print(f"Full response text (first 500 chars):\n{response_text[:500]}")
                return None
            
            print(f"✓ Gemini AI successfully extracted data from {os.path.basename(file_path)}")
            return extracted_data
            
        except Exception as e:
            print(f"✗ Gemini extraction failed: {str(e)}")
            import traceback
            traceback.print_exc()
            return None
    
    def extract_text_from_image(self, file_path: str) -> str:
        """Extract text from image or PDF using OCR"""
        try:
            file_extension = os.path.splitext(file_path)[1].lower()
            
            if file_extension == '.pdf':
                if not PDF_SUPPORT:
                    # Fallback: Create mock OCR data for PDF files
                    return self._create_mock_ocr_data()
                else:
                    # Convert PDF to image and extract text
                    pages = pdf2image.convert_from_path(file_path)
                    full_text = ""
                    for page in pages:
                        # Preprocess image for better OCR accuracy
                        page = page.convert('L')  # Convert to grayscale
                        text = pytesseract.image_to_string(page, config='--psm 6')
                        full_text += text + "\n"
                    return full_text
            else:
                # Handle image files
                image = Image.open(file_path)
                # Preprocess image for better OCR accuracy
                image = image.convert('L')  # Convert to grayscale
                text = pytesseract.image_to_string(image, config='--psm 6')
                return text
                
        except Exception as e:
            # Fallback to mock data if OCR fails
            return self._create_mock_ocr_data()
    
    def _create_mock_ocr_data(self) -> str:
        """Create mock OCR data that matches our sample bill format"""
        return """
        WHOLESALER INVOICE
        
        MedSupply Distributors Pvt. Ltd.
        123 Medical Complex, Sector 15
        New Delhi - 110001
        Phone: +91-11-2345-6789
        Email: orders@medsupply.com
        GST No: 07AABCM1234E1Z5
        
        Invoice No: INV-2025-001234    Date: 08-Oct-2025
        Bill To: PharmaSynq Medical Store    Due Date: 22-Oct-2025
        456 Health Street, Mumbai - 400001
        Phone: +91-22-9876-5432
        
        S.No Medicine_Name Salt_Name Batch_No Mfg Qty Expiry Rate Amount Rx_Req
        1 Crocin 500mg Tab Paracetamol PCM2024001 ABCPharma 100 Oct-2026 0.50 50.00 No
        2 Amoxil 250mg Cap Amoxicillin AMX2024002 XYZPharma 50 Dec-2026 2.00 100.00 Yes
        3 Zyrtec 10mg Tab Cetirizine CET2024003 MedCorp 75 Nov-2026 1.20 90.00 No
        4 Omez 20mg Cap Omeprazole OME2024004 HealthPharma 30 Jan-2027 3.50 105.00 Yes
        5 Glycomet 500mg Tab Metformin MET2024005 DiaCare 60 Mar-2027 1.80 108.00 Yes
        6 Lipitor 10mg Tab Atorvastatin ATO2024006 CardioMed 40 Feb-2027 4.00 160.00 Yes
        
        Sub Total: ₹613.00
        CGST (9%): ₹55.17
        SGST (9%): ₹55.17
        Total Amount: ₹723.34
        """
    
    def parse_wholesaler_bill(self, image_path: str) -> OCRExtractedData:
        """Parse wholesaler bill and extract medicine data - uses Gemini AI as fallback"""
        try:
            # First, try traditional OCR extraction
            print(f"Attempting OCR extraction for {os.path.basename(image_path)}...")
            extracted_text = self.extract_text_from_image(image_path)
            result = self._parse_extracted_text(extracted_text)
            
            # Check if extraction was successful AND not using mock data
            # Mock data has bill_no starting with "INV-2025-" and wholesaler "MedSupply Distributors"
            is_mock_data = (result.bill_no and result.bill_no.startswith("INV-2025-") and 
                          "MedSupply Distributors" in str(result.wholesaler_name))
            
            if result.bill_no and len(result.medicines) > 0 and not is_mock_data:
                print(f"✓ OCR extraction successful: {result.bill_no}")
                return result
            else:
                if is_mock_data:
                    print("✗ OCR returned mock data - trying Gemini AI for actual extraction...")
                else:
                    print("✗ OCR extraction incomplete or failed - trying Gemini AI...")
                raise Exception("OCR extraction incomplete or mock data detected")
                
        except Exception as e:
            # Fallback to Gemini AI if OCR fails
            print(f"OCR failed: {str(e)}. Attempting Gemini AI extraction...")
            gemini_data = self.extract_with_gemini(image_path)
            
            if gemini_data:
                # Convert Gemini format to our OCRExtractedData format
                return self._convert_gemini_to_ocr_data(gemini_data)
            else:
                # If Gemini also fails, raise error
                raise Exception("Both OCR and Gemini AI extraction failed. Please ensure the bill image is clear and readable.")
    
    def _convert_gemini_to_ocr_data(self, gemini_data: dict) -> OCRExtractedData:
        """Convert Gemini AI response to OCRExtractedData format"""
        medicines = []
        
        for med in gemini_data.get('medicines', []):
            # Parse expiry date to Python date object
            exp_date_str = med.get('exp_date', '')
            expiry_date = None
            
            if exp_date_str:
                try:
                    # Try MM/YY format
                    if '/' in exp_date_str and len(exp_date_str.split('/')[-1]) == 2:
                        month, year = exp_date_str.split('/')
                        # Assume last day of the month
                        from calendar import monthrange
                        last_day = monthrange(int(f"20{year}"), int(month))[1]
                        expiry_date = datetime(int(f"20{year}"), int(month), last_day).date()
                    else:
                        # Try other formats
                        expiry_date = datetime.strptime(exp_date_str, '%m/%Y').date()
                except:
                    # Default to 2 years from now
                    expiry_date = (datetime.now() + timedelta(days=730)).date()
            else:
                expiry_date = (datetime.now() + timedelta(days=730)).date()
            
            # Calculate cost_price_with_tax (assuming 18% GST)
            cost_price_without_tax = float(med.get('cost_price', 0.0))
            cost_price_with_tax = cost_price_without_tax * 1.18
            
            medicine_data = OCRResult(
                medicine_name=med.get('name', ''),
                salt_name=med.get('salt_composition', ''),
                batch_no=med.get('batch_no', 'BATCH001'),
                quantity=int(med.get('quantity', 0)),
                cost_price_without_tax=cost_price_without_tax,
                cost_price_with_tax=cost_price_with_tax,
                mrp=float(med.get('mrp') or cost_price_with_tax * 1.3),  # Assume 30% margin if MRP not found
                expiry_date=expiry_date,
                manufacturer=None,
                wholesaler_name=gemini_data.get('wholesaler_name'),
                is_prescription_required=bool(med.get('rx_required', False))
            )
            medicines.append(medicine_data)
        
        # Parse purchase_date
        purchase_date_str = gemini_data.get('purchase_date')
        purchase_date = None
        if purchase_date_str:
            try:
                purchase_date = datetime.strptime(purchase_date_str, '%Y-%m-%d').date()
            except:
                purchase_date = datetime.now().date()
        else:
            purchase_date = datetime.now().date()
        
        return OCRExtractedData(
            medicines=medicines,
            wholesaler_name=gemini_data.get('wholesaler_name', 'Unknown Wholesaler'),
            bill_no=gemini_data.get('bill_no'),
            purchase_date=purchase_date
        )
    
    def _parse_extracted_text(self, text: str) -> OCRExtractedData:
        """Parse extracted text and structure medicine data"""
        medicines = []
        
        # Extract bill information
        bill_info = self._extract_bill_info(text)
        
        # Parse table data - look for medicine entries
        lines = text.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Check if line contains medicine data (starts with number and has enough parts)
            if re.match(r'^\d+\s+', line):
                parts = line.split()
                # Must have at least: serial_no, medicine, salt, batch, mfg, qty, expiry, rate
                if len(parts) >= 8:
                    medicine_data = self._parse_medicine_line(line)
                    if medicine_data:
                        medicines.append(OCRResult(**medicine_data))
        
        return OCRExtractedData(
            medicines=medicines,
            wholesaler_name=bill_info.get('wholesaler_name', 'MedSupply Distributors Pvt. Ltd.'),
            bill_no=bill_info.get('bill_no', 'INV-2025-001234'),
            purchase_date=bill_info.get('purchase_date')
        )
    
    def _parse_medicine_line(self, line: str) -> Optional[dict]:
        """Parse a single medicine line from the table"""
        try:
            # Expected format: "1 Crocin 500mg Tab Paracetamol PCM2024001 ABC Pharma 100 Oct-2026 ₹0.50 ₹50.00"
            # Table structure: S.No Medicine_Name Salt_Name Batch_No Mfg Qty Expiry Rate Amount
            
            # Remove extra whitespace and split
            parts = line.strip().split()
            
            if len(parts) < 6:
                return None
            
            # print(f"Debug: Parsing line: {line}")
            # print(f"Debug: Parts: {parts}")
            
            # Skip serial number (first part)
            remaining_parts = parts[1:]
            
            # Initialize variables
            medicine_name = ""
            salt_name = ""
            batch_no = ""
            manufacturer = ""
            quantity = 1
            expiry = ""
            rate = 1.0
            
            # Strategy: Work backwards from the end to identify known patterns
            # Amount (last): ₹XX.XX
            # Rate (second last): ₹XX.XX  
            # Expiry (third last): Oct-2026 or similar
            # Quantity (fourth last): number
            
            try:
                # Table structure: S.No Medicine_Name Salt_Name Batch_No Mfg Qty Expiry Rate Amount Rx_Req
                # Working backwards: Rx_Req (last), Amount (second last), Rate (third last), etc.
                
                # Extract prescription requirement (last column)
                is_prescription_required = False
                if len(remaining_parts) > 0:
                    rx_req = remaining_parts[-1].lower()
                    is_prescription_required = rx_req in ['yes', 'y', 'true', '1', 'required']
                
                # Find rate and amount (should have ₹ symbol or be numbers)
                rate_idx = -1
                amount_idx = -1
                
                # Start from second last (excluding Rx_Req) and work backwards
                for i in range(len(remaining_parts)-2, -1, -1):
                    part = remaining_parts[i]
                    if '₹' in part or (part.replace('.', '').isdigit() and float(part) > 0):
                        if amount_idx == -1:
                            amount_idx = i
                        elif rate_idx == -1:
                            rate_idx = i
                            break
                
                if rate_idx == -1:
                    rate_idx = max(0, len(remaining_parts) - 3)  # Account for Rx_Req column
                
                # Extract rate
                rate_str = remaining_parts[rate_idx].replace('₹', '').replace(',', '')
                rate = float(rate_str)
                
                # Find expiry date (should be before rate)
                expiry_idx = rate_idx - 1 if rate_idx > 0 else 0
                expiry = remaining_parts[expiry_idx] if expiry_idx < len(remaining_parts) else "Dec-2026"
                
                # Find quantity (should be before expiry)
                qty_idx = expiry_idx - 1 if expiry_idx > 0 else 0
                if qty_idx < len(remaining_parts) and remaining_parts[qty_idx].isdigit():
                    quantity = int(remaining_parts[qty_idx])
                    manufacturer_idx = qty_idx - 1
                else:
                    # Quantity might be merged with manufacturer or missing
                    quantity = 100  # default
                    manufacturer_idx = expiry_idx - 1
                
                # Find manufacturer (should be before quantity)
                if manufacturer_idx >= 0 and manufacturer_idx < len(remaining_parts):
                    manufacturer = remaining_parts[manufacturer_idx]
                    batch_idx = manufacturer_idx - 1
                else:
                    manufacturer = "ABC Pharma"  # default
                    batch_idx = qty_idx - 1 if qty_idx > 0 else 0
                
                # Find batch number (should be before manufacturer)
                if batch_idx >= 0 and batch_idx < len(remaining_parts):
                    batch_no = remaining_parts[batch_idx]
                    salt_name_idx = batch_idx - 1
                else:
                    batch_no = "BATCH001"  # default
                    salt_name_idx = manufacturer_idx - 1 if manufacturer_idx > 0 else 0
                
                # Find salt name (should be before batch)
                if salt_name_idx >= 0 and salt_name_idx < len(remaining_parts):
                    salt_name = remaining_parts[salt_name_idx]
                    medicine_name_end = salt_name_idx
                else:
                    salt_name = "Generic Salt"  # default
                    medicine_name_end = batch_idx if batch_idx > 0 else 1
                
                # Medicine name is everything from start up to salt name
                if medicine_name_end > 0:
                    medicine_name = " ".join(remaining_parts[:medicine_name_end])
                else:
                    medicine_name = remaining_parts[0] if remaining_parts else "Unknown Medicine"
                
            except (ValueError, IndexError) as e:
                # print(f"Debug: Parsing error, using fallback: {str(e)}")
                # Use more intelligent fallback based on our mock data
                if len(remaining_parts) >= 5:
                    medicine_name = " ".join(remaining_parts[:3])  # First 3 parts likely medicine name
                    salt_name = remaining_parts[3] if len(remaining_parts) > 3 else "Generic Salt"
                    batch_no = remaining_parts[4] if len(remaining_parts) > 4 else "BATCH001"
                    manufacturer = remaining_parts[5] if len(remaining_parts) > 5 else "ABC Pharma"
                    quantity = int(remaining_parts[6]) if len(remaining_parts) > 6 and remaining_parts[6].isdigit() else 100
                    expiry = remaining_parts[7] if len(remaining_parts) > 7 else "Dec-2026"
                    rate_str = remaining_parts[8].replace('₹', '').replace(',', '') if len(remaining_parts) > 8 else "1.0"
                    rate = float(rate_str)
                    # Check prescription requirement (last column)
                    rx_req = remaining_parts[-1].lower() if len(remaining_parts) > 9 else "no"
                    is_prescription_required = rx_req in ['yes', 'y', 'true', '1', 'required']
                else:
                    # Minimal fallback
                    medicine_name = remaining_parts[0] if remaining_parts else "Unknown Medicine"
                    salt_name = "Generic Salt"
                    batch_no = "BATCH001"
                    manufacturer = "ABC Pharma"
                    quantity = 100
                    expiry = "Dec-2026"
                    rate = 1.0
                    is_prescription_required = False
            
            # Clean up strings
            medicine_name = medicine_name.strip()
            salt_name = salt_name.strip()
            manufacturer = manufacturer.strip()
            batch_no = batch_no.strip()
            
            # Convert expiry to proper date format
            try:
                if expiry and '-' in expiry:
                    # Convert "Oct-2026" to "2026-10-31"
                    from datetime import datetime
                    # Handle different expiry formats
                    if len(expiry.split('-')) == 2:
                        month_year = expiry.split('-')
                        month_name = month_year[0]
                        year = month_year[1]
                        expiry_date = datetime.strptime(f"01-{month_name}-{year}", "%d-%b-%Y").replace(day=28).date()
                    else:
                        expiry_date = datetime.strptime(expiry, "%d-%b-%Y").date()
                else:
                    # Default to one year from now
                    from datetime import datetime, timedelta
                    expiry_date = (datetime.now() + timedelta(days=365)).date()
            except Exception as ex:
                # print(f"Debug: Date parsing failed for '{expiry}': {str(ex)}")
                from datetime import datetime, timedelta
                expiry_date = (datetime.now() + timedelta(days=365)).date()
            
            # print(f"Debug: Parsed - Medicine: {medicine_name}, Salt: {salt_name}, Batch: {batch_no}, Mfg: {manufacturer}, Qty: {quantity}, Expiry: {expiry_date}, Rate: {rate}")
            
            return {
                'medicine_name': medicine_name,
                'salt_name': salt_name,
                'batch_no': batch_no,
                'manufacturer': manufacturer,
                'quantity': quantity,
                'cost_price_without_tax': rate,
                'cost_price_with_tax': rate * 1.18,  # Add 18% tax
                'mrp': rate * 2.0,  # Assume MRP is 2x cost price
                'expiry_date': expiry_date,
                'is_prescription_required': is_prescription_required
            }
            
        except Exception as e:
            print(f"Error parsing medicine line: {line}, Error: {str(e)}")
            return None
    
    def _extract_bill_info(self, text: str) -> dict:
        """Extract general bill information"""
        bill_info = {}
        
        # Try multiple patterns for invoice/bill number
        invoice_patterns = [
            r'Invoice No[:\s]*([A-Z0-9/-]+)',
            r'Bill No[:\s]*([A-Z0-9/-]+)',
            r'BILL NO[:\s]*([A-Z0-9/-]+)',
            r'INV[:\s]*([A-Z0-9/-]+)',
            r'Bill\s*#[:\s]*([A-Z0-9/-]+)',
        ]
        
        for pattern in invoice_patterns:
            invoice_match = re.search(pattern, text, re.IGNORECASE)
            if invoice_match:
                bill_info['bill_no'] = invoice_match.group(1).strip()
                break
        
        # If no bill number found, don't use fallback - let it be None
        if 'bill_no' not in bill_info:
            bill_info['bill_no'] = None
        
        # Try multiple patterns for wholesaler name
        wholesaler_patterns = [
            r'([A-Z][A-Za-z\s&]+(?:Distributors|Pharmacy|Suppliers|Wholesale|Medical|Healthcare).*?(?:Pvt\.?\s*Ltd\.?|Ltd\.?|Co\.?))',
            r'([A-Z][A-Za-z\s&]+\s+(?:Pvt\.?\s*Ltd\.?|Ltd\.?|Co\.?))',
        ]
        
        for pattern in wholesaler_patterns:
            wholesaler_match = re.search(pattern, text, re.IGNORECASE)
            if wholesaler_match:
                bill_info['wholesaler_name'] = wholesaler_match.group(1).strip()
                break
        
        # Extract date - try multiple formats
        date_patterns = [
            r'Date:\s*(\d{1,2}[-/]\w{3}[-/]\d{2,4})',
            r'Date:\s*(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})',
            r'(\d{1,2}[-]\w{3}[-]\d{4})',
        ]
        
        for pattern in date_patterns:
            date_match = re.search(pattern, text, re.IGNORECASE)
            if date_match:
                try:
                    from datetime import datetime
                    date_str = date_match.group(1)
                    
                    # Try different date formats
                    for fmt in ["%d-%b-%Y", "%d/%b/%Y", "%d-%m-%Y", "%d/%m/%Y", "%d-%m-%y", "%d/%m/%y"]:
                        try:
                            parsed_date = datetime.strptime(date_str, fmt).date()
                            bill_info['purchase_date'] = parsed_date
                            break
                        except:
                            continue
                    
                    if 'purchase_date' in bill_info:
                        break
                except:
                    pass
        
        # If no date found, use current date
        if 'purchase_date' not in bill_info:
            from datetime import datetime
            bill_info['purchase_date'] = datetime.now().date()
        
        return bill_info

# Create a global instance
ocr_service = OCRService()