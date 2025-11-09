# 📊 PharmaSynq System Diagrams

## 🎯 USE-CASE DIAGRAM

```mermaid
graph TB
    %% Actors
    Admin[👤 Admin]
    Pharmacist[👤 Pharmacist]
    Customer[👤 Customer]
    System[🖥️ System]

    %% Use Cases - Authentication
    Login[🔐 Login to System]
    Logout[🚪 Logout]

    %% Use Cases - Medicine Management
    AddMedicine[➕ Add Medicine]
    EditMedicine[✏️ Edit Medicine]
    DeleteMedicine[🗑️ Delete Medicine]
    SearchMedicine[🔍 Search Medicine]
    ViewInventory[📦 View Inventory]
    CheckStock[📊 Check Stock Levels]

    %% Use Cases - OCR & Wholesaler Bills
    UploadBill[📄 Upload Wholesaler Bill]
    ProcessOCR[🤖 Process OCR Data]
    ReviewOCRData[👁️ Review OCR Results]
    ConfirmOCRData[✅ Confirm OCR Data]

    %% Use Cases - Sales Management
    CreateSale[🛒 Create New Sale]
    AddToCart[🛍️ Add Items to Cart]
    ProcessPayment[💳 Process Payment]
    GenerateBill[🧾 Generate Customer Bill]
    ViewSalesHistory[📈 View Sales History]
    DownloadBill[⬇️ Download Bill PDF]

    %% Use Cases - Prescription Management
    UploadPrescription[📋 Upload Prescription]
    ValidatePrescription[✔️ Validate Prescription]
    CheckPrescriptionReq[💊 Check Prescription Requirement]

    %% Use Cases - Notifications & Alerts
    ViewNotifications[🔔 View Notifications]
    CheckExpiry[⏰ Check Medicine Expiry]
    CheckLowStock[📉 Check Low Stock]
    SendAlerts[🚨 Send System Alerts]

    %% Use Cases - Dashboard & Reports
    ViewDashboard[📊 View Dashboard]
    ViewAnalytics[📈 View Analytics]
    GenerateReports[📋 Generate Reports]

    %% Use Cases - System Management
    ManageUsers[👥 Manage Users]
    ConfigureSystem[⚙️ Configure System]
    BackupData[💾 Backup Data]
    RestoreData[🔄 Restore Data]

    %% Actor Relationships
    Admin --> Login
    Admin --> Logout
    Admin --> ManageUsers
    Admin --> ConfigureSystem
    Admin --> BackupData
    Admin --> RestoreData
    Admin --> ViewDashboard
    Admin --> ViewAnalytics
    Admin --> GenerateReports

    Pharmacist --> Login
    Pharmacist --> Logout
    Pharmacist --> AddMedicine
    Pharmacist --> EditMedicine
    Pharmacist --> DeleteMedicine
    Pharmacist --> SearchMedicine
    Pharmacist --> ViewInventory
    Pharmacist --> CheckStock
    Pharmacist --> UploadBill
    Pharmacist --> ReviewOCRData
    Pharmacist --> ConfirmOCRData
    Pharmacist --> CreateSale
    Pharmacist --> AddToCart
    Pharmacist --> ProcessPayment
    Pharmacist --> GenerateBill
    Pharmacist --> ViewSalesHistory
    Pharmacist --> DownloadBill
    Pharmacist --> UploadPrescription
    Pharmacist --> ValidatePrescription
    Pharmacist --> CheckPrescriptionReq
    Pharmacist --> ViewNotifications
    Pharmacist --> ViewDashboard

    Customer --> UploadPrescription

    System --> ProcessOCR
    System --> CheckExpiry
    System --> CheckLowStock
    System --> SendAlerts

    %% Include Relationships
    UploadBill --> ProcessOCR
    CreateSale --> CheckPrescriptionReq
    CreateSale --> CheckStock
    ProcessPayment --> GenerateBill
    System --> ViewNotifications
```

---

## 🔄 ACTIVITY DIAGRAM - Medicine Management Workflow

```mermaid
flowchart TD
    Start([🚀 Start]) --> Login{🔐 Login}
    Login -->|Success| Dashboard[📊 Dashboard]
    Login -->|Failed| LoginError[❌ Login Error]
    LoginError --> Login

    Dashboard --> ChooseAction{Choose Action}
    
    %% Medicine Management Path
    ChooseAction -->|Manage Inventory| ViewInventory[📦 View Inventory]
    ViewInventory --> InventoryAction{Inventory Action}
    
    InventoryAction -->|Add New| AddMedicine[➕ Add Medicine]
    InventoryAction -->|Edit Existing| SearchMedicine[🔍 Search Medicine]
    SearchMedicine --> SelectMedicine[🎯 Select Medicine]
    SelectMedicine --> EditMedicine[✏️ Edit Medicine]
    
    AddMedicine --> FillMedicineData[📝 Fill Medicine Data]
    EditMedicine --> UpdateMedicineData[📝 Update Medicine Data]
    
    FillMedicineData --> ValidateData{✅ Validate Data}
    UpdateMedicineData --> ValidateData
    
    ValidateData -->|Valid| SaveMedicine[💾 Save Medicine]
    ValidateData -->|Invalid| ShowError[❌ Show Validation Error]
    ShowError --> FillMedicineData
    
    SaveMedicine --> UpdateInventory[🔄 Update Inventory]
    UpdateInventory --> SuccessMessage[✅ Success Message]
    
    %% OCR Wholesaler Bill Path
    ChooseAction -->|Process Bill| UploadBill[📄 Upload Wholesaler Bill]
    UploadBill --> ValidateFile{📋 Validate File}
    ValidateFile -->|Invalid| FileError[❌ File Error]
    FileError --> UploadBill
    
    ValidateFile -->|Valid| ProcessOCR[🤖 Process OCR]
    ProcessOCR --> ExtractData[📊 Extract Medicine Data]
    ExtractData --> ReviewData[👁️ Review OCR Results]
    
    ReviewData --> ConfirmAction{Confirm Data?}
    ConfirmAction -->|Edit Required| EditOCRData[✏️ Edit OCR Data]
    EditOCRData --> ReviewData
    
    ConfirmAction -->|Confirm| SaveOCRData[💾 Save OCR Data]
    SaveOCRData --> UpdateStock[📊 Update Stock Levels]
    UpdateStock --> SuccessMessage
    
    %% Sales Process Path
    ChooseAction -->|Make Sale| CreateSale[🛒 Create New Sale]
    CreateSale --> SearchMeds[🔍 Search Medicines]
    SearchMeds --> SelectMeds[🎯 Select Medicines]
    SelectMeds --> AddToCart[🛍️ Add to Cart]
    
    AddToCart --> MoreItems{Add More Items?}
    MoreItems -->|Yes| SearchMeds
    MoreItems -->|No| CheckPrescription{💊 Prescription Required?}
    
    CheckPrescription -->|Yes| UploadPrescription[📋 Upload Prescription]
    UploadPrescription --> ValidatePrescription[✔️ Validate Prescription]
    ValidatePrescription --> PrescriptionValid{Valid?}
    PrescriptionValid -->|No| PrescriptionError[❌ Prescription Error]
    PrescriptionError --> UploadPrescription
    PrescriptionValid -->|Yes| ProcessPayment[💳 Process Payment]
    
    CheckPrescription -->|No| ProcessPayment
    ProcessPayment --> PaymentSuccess{Payment Success?}
    PaymentSuccess -->|No| PaymentError[❌ Payment Error]
    PaymentError --> ProcessPayment
    
    PaymentSuccess -->|Yes| GenerateBill[🧾 Generate Customer Bill]
    GenerateBill --> UpdateStock2[📉 Update Stock Levels]
    UpdateStock2 --> SaveSale[💾 Save Sale Record]
    SaveSale --> PrintBill[🖨️ Print/Download Bill]
    
    %% Notification Path
    ChooseAction -->|View Alerts| ViewNotifications[🔔 View Notifications]
    ViewNotifications --> CheckAlerts{Check Alert Type}
    CheckAlerts -->|Expiry| ViewExpiry[⏰ View Expiring Medicines]
    CheckAlerts -->|Low Stock| ViewLowStock[📉 View Low Stock Items]
    CheckAlerts -->|General| ViewGeneral[📢 View General Notifications]
    
    %% End Points
    SuccessMessage --> ChooseAction
    PrintBill --> ChooseAction
    ViewExpiry --> ChooseAction
    ViewLowStock --> ChooseAction
    ViewGeneral --> ChooseAction
    
    ChooseAction -->|Logout| Logout[🚪 Logout]
    Logout --> End([🏁 End])
```

---

## 🔄 ACTIVITY DIAGRAM - Sales Transaction Flow

```mermaid
flowchart TD
    Start([🚀 Start Sale]) --> InitSale[🛒 Initialize New Sale]
    InitSale --> CustomerInfo{💳 Customer Info Required?}
    
    CustomerInfo -->|Yes| EnterCustomer[👤 Enter Customer Details]
    CustomerInfo -->|No| SearchProducts[🔍 Search Products]
    EnterCustomer --> SearchProducts
    
    SearchProducts --> SelectProduct[🎯 Select Product]
    SelectProduct --> CheckAvailability{📦 Check Availability}
    
    CheckAvailability -->|Out of Stock| StockError[❌ Out of Stock Error]
    StockError --> SearchProducts
    
    CheckAvailability -->|Available| CheckPrescription{💊 Prescription Required?}
    
    CheckPrescription -->|Yes| HasPrescription{📋 Has Prescription?}
    HasPrescription -->|No| RequestPrescription[📄 Request Prescription Upload]
    RequestPrescription --> UploadPrescription[⬆️ Upload Prescription]
    UploadPrescription --> ValidatePrescription[✔️ Validate Prescription]
    
    ValidatePrescription --> PrescriptionValid{Valid Prescription?}
    PrescriptionValid -->|No| PrescriptionError[❌ Invalid Prescription]
    PrescriptionError --> RequestPrescription
    
    PrescriptionValid -->|Yes| AddToCart[🛍️ Add to Cart]
    HasPrescription -->|Yes| AddToCart
    CheckPrescription -->|No| AddToCart
    
    AddToCart --> UpdateCart[🔄 Update Cart Total]
    UpdateCart --> MoreItems{➕ Add More Items?}
    
    MoreItems -->|Yes| SearchProducts
    MoreItems -->|No| ReviewCart[👁️ Review Cart]
    
    ReviewCart --> ApplyDiscount{💰 Apply Discount?}
    ApplyDiscount -->|Yes| EnterDiscount[📝 Enter Discount]
    EnterDiscount --> CalculateTotal[🧮 Calculate Final Total]
    ApplyDiscount -->|No| CalculateTotal
    
    CalculateTotal --> ConfirmSale{✅ Confirm Sale?}
    ConfirmSale -->|No| ReviewCart
    
    ConfirmSale -->|Yes| ProcessPayment[💳 Process Payment]
    ProcessPayment --> PaymentMethod{Payment Method}
    
    PaymentMethod -->|Cash| CashPayment[💵 Cash Payment]
    PaymentMethod -->|Card| CardPayment[💳 Card Payment]
    PaymentMethod -->|Digital| DigitalPayment[📱 Digital Payment]
    
    CashPayment --> CalculateChange[💰 Calculate Change]
    CardPayment --> ProcessCard[🏧 Process Card]
    DigitalPayment --> ProcessDigital[📲 Process Digital]
    
    CalculateChange --> PaymentComplete[✅ Payment Complete]
    ProcessCard --> PaymentComplete
    ProcessDigital --> PaymentComplete
    
    PaymentComplete --> UpdateInventory[📦 Update Inventory]
    UpdateInventory --> GenerateInvoice[🧾 Generate Invoice]
    GenerateInvoice --> CreatePDF[📄 Create PDF Bill]
    CreatePDF --> SaveTransaction[💾 Save Transaction]
    
    SaveTransaction --> PrintOptions{🖨️ Print Options}
    PrintOptions -->|Print Receipt| PrintReceipt[🖨️ Print Receipt]
    PrintOptions -->|Email| EmailReceipt[📧 Email Receipt]
    PrintOptions -->|SMS| SMSReceipt[📱 SMS Receipt]
    
    PrintReceipt --> TransactionComplete[✅ Transaction Complete]
    EmailReceipt --> TransactionComplete
    SMSReceipt --> TransactionComplete
    
    TransactionComplete --> NewSale{🔄 New Sale?}
    NewSale -->|Yes| InitSale
    NewSale -->|No| End([🏁 End])
```

---

## 📊 USE-CASE DESCRIPTIONS

### 🔐 **Authentication Use Cases**
- **Login**: User authentication with username/password
- **Logout**: Secure session termination

### 📦 **Inventory Management Use Cases**
- **Add Medicine**: Create new medicine records with complete details
- **Edit Medicine**: Update existing medicine information
- **Delete Medicine**: Remove medicines from inventory
- **Search Medicine**: Find medicines by name, salt, batch, etc.
- **View Inventory**: Display all medicines with stock levels
- **Check Stock**: Monitor stock levels and low stock alerts

### 🤖 **OCR & Bill Processing Use Cases**
- **Upload Wholesaler Bill**: Upload PDF/image files for processing
- **Process OCR Data**: Extract medicine data using OCR technology
- **Review OCR Results**: Verify extracted data accuracy
- **Confirm OCR Data**: Save verified data to inventory

### 🛒 **Sales Management Use Cases**
- **Create New Sale**: Initialize point-of-sale transaction
- **Add Items to Cart**: Build customer shopping cart
- **Process Payment**: Handle various payment methods
- **Generate Customer Bill**: Create PDF receipts
- **View Sales History**: Access transaction records
- **Download Bill PDF**: Retrieve customer receipts

### 💊 **Prescription Management Use Cases**
- **Upload Prescription**: Customer/pharmacist prescription upload
- **Validate Prescription**: Verify prescription authenticity
- **Check Prescription Requirement**: Verify if medicine needs prescription

### 🔔 **Notification System Use Cases**
- **View Notifications**: Display system alerts
- **Check Medicine Expiry**: Monitor expiring medicines
- **Check Low Stock**: Alert for low inventory levels
- **Send System Alerts**: Automated notification delivery

### 📊 **Analytics & Reporting Use Cases**
- **View Dashboard**: Display key performance metrics
- **View Analytics**: Sales trends and inventory analytics
- **Generate Reports**: Create detailed business reports

### 👥 **Administration Use Cases**
- **Manage Users**: User account management (Admin only)
- **Configure System**: System settings and preferences
- **Backup Data**: Database backup operations
- **Restore Data**: Database restore operations

---

## 🎯 **Key System Actors**

1. **👤 Admin**: Full system access, user management, system configuration
2. **👤 Pharmacist**: Daily operations, sales, inventory, OCR processing
3. **👤 Customer**: Prescription uploads, bill requests
4. **🖥️ System**: Automated processes, notifications, OCR processing

---

*These diagrams represent the complete functional scope of the PharmaSynq Pharmacy Management System*