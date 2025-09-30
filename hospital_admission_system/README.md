# Hospital Admission Assistant

A comprehensive hospital management and patient booking system built with Python and Streamlit. This system streamlines patient interactions with the hospital by providing clear, categorized information and tools for common medical services.

## 🏥 Features

### Main Services
- **🏠 Home**: Overview of all hospital services and quick access
- **👨‍⚕️ OPD (Out-Patient Department)**: Doctor consultations and appointments
- **📋 Monthly Checkup**: Health screening packages
- **🧪 Lab Test**: Diagnostic tests and report management
- **🚨 Emergency**: 24/7 emergency services
- **📝 My Appointments**: Appointment management
- **⭐ Patient Feedback**: Reviews and testimonials

## 🎯 Detailed Features

### 1. OPD (Out-Patient Department)
- **Doctor Timetable & Appointments**: View available doctors by specialty with consultation hours and fees
- **Department-wise Filtering**: Browse doctors by medical department (Cardiology, Neurology, etc.)
- **Real-time Booking**: Book appointment slots directly through the app
- **Doctor Profiles**: Detailed information including ratings, experience, and qualifications

### 2. Monthly Checkup Packages
- **Health Screening Packages**: 8 comprehensive packages for different age groups and needs
  - Basic Health Screening
  - Executive Wellness Package
  - Senior Citizen Package
  - Women's Health Package
  - Men's Health Package
  - Cardiac Health Package
  - Diabetes Management Package
  - Annual Physical Checkup
- **Package Details & Pricing**: Complete breakdown of tests included and transparent pricing
- **File Handling**: Checkup bookings saved to `checkup_bookings.txt` with confirmation details
- **Age-appropriate Recommendations**: Packages tailored for specific age groups

### 3. Lab Test Services
- **Comprehensive Test Database**: 22+ diagnostic tests across multiple categories
  - Blood Tests
  - Sample Analysis
  - Imaging & Diagnostics
  - Hormonal Tests
- **Test Information & Prerequisites**: Detailed requirements, fasting needs, sample types
- **Report Management**: Generate, view, and download lab reports
- **Price Transparency**: Clear pricing for all individual tests
- **Smart Search**: Filter tests by category, price, or search terms

### 4. Patient Experience Features
- **Patient Testimonials**: Real patient reviews and ratings for services
- **Service Ratings**: Star ratings and feedback for doctors, lab services, and packages
- **Appointment History**: Complete booking history with status tracking
- **File Persistence**: All data saved in JSON, CSV, and text formats

## 🏗️ Technical Architecture

### Backend (hospital_backend.py)
- **Object-Oriented Design**: 4-level inheritance hierarchy
  - `MedicalEntity` (Base class)
  - `MedicalService` (Service-based entities)
  - `Doctor`, `LabTest`, `HealthPackage` (Specific services)
  - `Appointment` classes with specializations

### Data Management
- **Synthetic Data Generation**: Realistic hospital data with Sri Lankan context
- **File Handling**: Multiple file formats for different data types
  - JSON for appointments and structured data
  - CSV for patient records and analytics
  - Text files for checkup bookings
  - Separate folder for lab reports

### UI (hospital_ui.py)
- **Streamlit Framework**: Modern, responsive web interface
- **Service-based Navigation**: Intuitive categorization of hospital services
- **Real-time Booking**: Interactive forms with validation
- **Data Visualization**: Statistics and analytics dashboards

## 📋 Use Cases Implemented

### Primary Use Cases
1. **Doctor Consultation Booking**
   - Search doctors by department
   - View availability and time slots
   - Book appointments with confirmation
   - Manage appointment history

2. **Health Package Booking**
   - Browse packages by age group and price
   - Compare package features
   - Book comprehensive checkups
   - Receive booking confirmation in text file

3. **Lab Test Scheduling**
   - Search tests by category or symptoms
   - View test requirements and preparation
   - Schedule tests with time preferences
   - Generate and download reports

4. **Emergency Services**
   - 24/7 emergency contact information
   - Priority consultation booking
   - Emergency procedure guidelines

### Advanced Features
- **Patient Feedback System**: Submit and view reviews
- **Appointment Management**: Cancel, reschedule, and track appointments
- **Report Generation**: Automated lab report creation
- **Data Analytics**: Hospital statistics and patient insights

## 🚀 Getting Started

### Installation
```bash
# Clone or download the hospital_admission_system folder
cd hospital_admission_system

# Install required packages
pip install -r requirements.txt
```

### Running the Application
```bash
# Start the Streamlit application
streamlit run hospital_ui.py
```

### Testing the Backend
```bash
# Run the backend demo
python hospital_backend.py
```

## 📊 Data Structure

### Generated Data
- **12 Medical Departments**: Cardiology, Neurology, Orthopedics, etc.
- **30+ Doctors**: With realistic qualifications and schedules
- **22+ Lab Tests**: Comprehensive diagnostic offerings
- **8 Health Packages**: Age and condition-specific packages
- **50+ Patient Reviews**: Authentic feedback and testimonials

### File Organization
```
hospital_admission_system/
├── hospital_backend.py      # Core system logic
├── hospital_ui.py          # Streamlit interface
├── requirements.txt        # Dependencies
├── README.md              # This file
└── hospital_data/         # Created when system runs
    ├── appointments.json   # All appointments
    ├── patients.csv       # Patient records
    ├── checkup_bookings.txt # Health checkup bookings
    └── lab_reports/       # Generated lab reports
```

## 🎨 User Interface Features

### Modern Design
- **Responsive Layout**: Works on desktop and mobile
- **Color-coded Services**: Visual distinction between service types
- **Intuitive Navigation**: Clear service categories in sidebar
- **Professional Styling**: Hospital-appropriate color scheme

### Interactive Elements
- **Real-time Filtering**: Dynamic search and filter options
- **Appointment Booking**: Step-by-step booking process
- **Data Visualization**: Charts and statistics
- **File Downloads**: CSV exports and report downloads

## 🔧 System Capabilities

### File Handling
- **JSON Storage**: Structured appointment data
- **CSV Management**: Patient records and analytics
- **Text File Generation**: Human-readable checkup bookings
- **Report Creation**: Automated lab report generation

### Data Analysis
- **Statistical Analysis**: Department and service analytics
- **Patient Insights**: Booking patterns and demographics
- **Service Metrics**: Ratings and performance tracking
- **Export Functionality**: Data export in multiple formats

## 🏥 Hospital Services Covered

### Medical Departments
- Cardiology - Heart and cardiovascular health
- Neurology - Brain and nervous system
- Orthopedics - Bones and joints
- Pediatrics - Children's health
- General Medicine - Primary care
- Surgery - Surgical procedures
- Dermatology - Skin conditions
- Psychiatry - Mental health
- Gynecology - Women's health
- ENT - Ear, nose, and throat
- Ophthalmology - Eye care
- Emergency Medicine - Critical care

### Lab Services
- **Blood Tests**: CBC, Blood Sugar, Lipid Profile
- **Imaging**: X-Ray, Ultrasound, Mammography
- **Specialized Tests**: Thyroid, Vitamin levels, Cardiac markers
- **Sample Analysis**: Urine, Stool analysis

## 🎯 Key Differentiators

1. **Comprehensive Service Coverage**: All major hospital services in one system
2. **File-based Persistence**: Real data storage and retrieval
3. **Sri Lankan Context**: Localized names, prices in LKR, realistic data
4. **Professional UI**: Hospital-grade interface design
5. **Complete Workflow**: From booking to report generation
6. **Patient-Centric**: Designed from patient perspective

## 📈 Future Enhancements

- Integration with actual hospital databases
- SMS and email notifications
- Online payment processing
- Doctor availability calendar sync
- Telemedicine consultation features
- Mobile app development

## 🤝 Contributing

This system demonstrates comprehensive healthcare management capabilities and can be extended for real-world hospital implementations.

## 📝 License

Educational project for AI/ML coursework demonstrating Python programming, OOP concepts, and web application development.

---

**Hospital Admission Assistant** - Streamlining healthcare access through technology 🏥✨