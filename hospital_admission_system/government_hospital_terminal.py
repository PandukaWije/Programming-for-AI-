"""
Government Hospital System - Terminal-Based Application
Complete self-contained terminal interface for Sri Lankan government hospital clinic booking system
Pure Python implementation with no external dependencies for assignment submission
"""

import json
import os
import csv
import random
import re
from datetime import datetime, timedelta
from uuid import uuid4

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title):
    """Print a formatted header"""
    print("\n" + "=" * 80)
    print(f"🏥 {title.center(76)} 🏥")
    print("=" * 80)

def print_section(title):
    """Print a section header"""
    print(f"\n📋 {title}")
    print("-" * 60)

def print_success(message):
    """Print success message"""
    print(f"\n✅ {message}")

def print_error(message):
    """Print error message"""
    print(f"\n❌ {message}")

def print_info(message):
    """Print info message"""
    print(f"\n💡 {message}")

def print_warning(message):
    """Print warning message"""
    print(f"\n⚠️  {message}")

def get_input(prompt, required=True):
    """Get user input with validation"""
    while True:
        value = input(f"\n{prompt}: ").strip()
        if value or not required:
            return value
        print_error("This field is required. Please enter a value.")

def get_number_input(prompt, min_val=None, max_val=None):
    """Get numeric input with validation"""
    while True:
        try:
            value = int(input(f"\n{prompt}: "))
            if min_val is not None and value < min_val:
                print_error(f"Value must be at least {min_val}")
                continue
            if max_val is not None and value > max_val:
                print_error(f"Value must be at most {max_val}")
                continue
            return value
        except ValueError:
            print_error("Please enter a valid number")

def get_choice(prompt, options):
    """Get user choice from a list of options"""
    print(f"\n{prompt}")
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")
    
    while True:
        try:
            choice = int(input(f"\nEnter your choice (1-{len(options)}): "))
            if 1 <= choice <= len(options):
                return choice - 1
            print_error(f"Please enter a number between 1 and {len(options)}")
        except ValueError:
            print_error("Please enter a valid number")

def wait_for_enter():
    """Wait for user to press enter"""
    input("\nPress Enter to continue...")

# ============================================================================
# VALIDATION FUNCTIONS
# ============================================================================

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Validate Sri Lankan phone number"""
    pattern = r'^(\+94|94|0)?[1-9][0-9]{8}$'
    return re.match(pattern, phone) is not None

def validate_name(name):
    """Validate name format"""
    pattern = r'^[a-zA-Z\s\.\'\-]{2,50}$'
    return re.match(pattern, name) is not None

# ============================================================================
# DATA CLASSES
# ============================================================================

class GovernmentHospitalData:
    """Static data for government hospitals"""
    
    GOVERNMENT_HOSPITALS = {
        'Colombo': {
            'Teaching': ['National Hospital of Sri Lanka', 'Lady Ridgeway Hospital'],
            'District': ['Colombo South Teaching Hospital']
        },
        'Kandy': {
            'Teaching': ['Teaching Hospital Kandy', 'Sirimavo Bandaranaike Specialized Children\'s Hospital'],
            'Base': ['Kandy General Hospital']
        },
        'Galle': {
            'Teaching': ['Teaching Hospital Karapitiya'],
            'District': ['District General Hospital Galle']
        },
        'Kurunegala': {
            'Provincial': ['Provincial General Hospital Kurunegala'],
            'Base': ['Base Hospital Kurunegala']
        },
        'Anuradhapura': {
            'Teaching': ['Teaching Hospital Anuradhapura'],
            'District': ['District General Hospital Anuradhapura']
        },
        'Jaffna': {
            'Teaching': ['Teaching Hospital Jaffna'],
            'District': ['District General Hospital Jaffna']
        },
        'Batticaloa': {
            'District': ['District General Hospital Batticaloa'],
            'Base': ['Base Hospital Batticaloa']
        },
        'Matara': {
            'District': ['District General Hospital Matara'],
            'Base': ['Base Hospital Matara']
        }
    }
    
    LOCATIONS = list(GOVERNMENT_HOSPITALS.keys())
    
    DEPARTMENTS = [
        'General Medicine', 'Cardiology', 'Neurology', 'Orthopedics', 
        'Pediatrics', 'Surgery', 'Dermatology', 'Psychiatry',
        'Gynecology', 'ENT', 'Ophthalmology', 'Emergency Medicine'
    ]
    
    DOCTORS = {
        'General Medicine': ['Dr. Samantha Perera', 'Dr. Kamal Dissanayake', 'Dr. Sunitha Bandara'],
        'Cardiology': ['Dr. Nimal Silva', 'Dr. Rajesh Kumar', 'Dr. Priyanka Fernando'],
        'Neurology': ['Dr. Priya Fernandez', 'Dr. Arjun Mendis', 'Dr. Sarah de Silva'],
        'Orthopedics': ['Dr. Chaminda Rathnayake', 'Dr. Lakshmi Jayawardena'],
        'Pediatrics': ['Dr. Malini Wijesinghe', 'Dr. Rohan Gunawardena'],
        'Surgery': ['Dr. Tharaka Amarasinghe', 'Dr. Indira Wickramasinghe'],
        'Dermatology': ['Dr. Chathuri Gunasekara', 'Dr. Nuwan Perera'],
        'Psychiatry': ['Dr. Mahesh Fernando', 'Dr. Anoma Rajapakse'],
        'Gynecology': ['Dr. Dilani Seneviratne', 'Dr. Ruwani Cooray'],
        'ENT': ['Dr. Asanka Jayasinghe', 'Dr. Thilini Ratnayake'],
        'Ophthalmology': ['Dr. Chamara Liyanage', 'Dr. Nadeesha Silva'],
        'Emergency Medicine': ['Dr. Dinesh Kumara', 'Dr. Shanika Mendis']
    }
    
    LAB_TESTS = {
        "Blood Tests": [
            "Full Blood Count (FBC)",
            "Blood Sugar (Fasting)",
            "Blood Sugar (Random)",
            "HbA1c (Diabetes)",
            "Blood Grouping & Rh"
        ],
        "Biochemistry": [
            "Liver Function Test",
            "Kidney Function Test", 
            "Lipid Profile",
            "Thyroid Function Test",
            "Serum Electrolytes"
        ],
        "Microbiology": [
            "Urine Culture",
            "Blood Culture",
            "Stool Culture",
            "Sputum Culture",
            "Wound Swab Culture"
        ],
        "Hematology": [
            "ESR (Erythrocyte Sedimentation Rate)",
            "Bleeding Time",
            "Clotting Time",
            "Platelet Count",
            "Hemoglobin Electrophoresis"
        ],
        "Cardiology Tests": [
            "ECG (Electrocardiogram)",
            "Cardiac Enzymes",
            "Troponin Test",
            "BNP Test",
            "D-Dimer"
        ],
        "Clinical Chemistry": [
            "Serum Creatinine",
            "Blood Urea",
            "Serum Protein",
            "Albumin",
            "Bilirubin"
        ],
        "Immunology": [
            "HIV Test",
            "Hepatitis B Surface Antigen",
            "Hepatitis C Antibody",
            "VDRL (Syphilis)",
            "Dengue Antigen/Antibody"
        ],
        "Pathology": [
            "Pap Smear",
            "Biopsy Examination",
            "Fine Needle Aspiration",
            "Histopathology",
            "Cytology"
        ]
    }
    
    MEDICINES = [
        "Paracetamol 500mg",
        "Amoxicillin 250mg",
        "Amoxicillin 500mg",
        "Aspirin 75mg",
        "Metformin 500mg",
        "Atorvastatin 20mg",
        "Amlodipine 5mg",
        "Omeprazole 20mg",
        "Salbutamol Inhaler",
        "Vitamin B Complex",
        "Iron Tablets",
        "ORS Packets"
    ]

# ============================================================================
# BOOKING MANAGER
# ============================================================================

class TerminalBookingManager:
    """Terminal-based booking management system"""
    
    def __init__(self, data_folder='hospital_data'):
        self.data_folder = data_folder
        self.bookings_file = os.path.join(data_folder, 'clinic_bookings.json')
        self.pharmacy_tokens_file = os.path.join(data_folder, 'pharmacy_tokens.json')
        self.lab_tests_file = os.path.join(data_folder, 'lab_test_bookings.json')
        self.patients_file = os.path.join(data_folder, 'patients.json')
        self._initialize_files()
    
    def _initialize_files(self):
        """Initialize data files"""
        if not os.path.exists(self.data_folder):
            os.makedirs(self.data_folder)
        
        for file_path in [self.bookings_file, self.pharmacy_tokens_file, 
                         self.lab_tests_file, self.patients_file]:
            if not os.path.exists(file_path):
                with open(file_path, 'w') as f:
                    json.dump([], f)
    
    def _load_data(self, file_path):
        """Load data from JSON file"""
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except:
            return []
    
    def _save_data(self, file_path, data):
        """Save data to JSON file"""
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2, default=str)
    
    def book_clinic_appointment(self, booking_data):
        """Book a clinic appointment"""
        try:
            booking_id = str(uuid4())[:8].upper()
            queue_number = random.randint(1, 20)
            
            booking = {
                'booking_id': booking_id,
                'patient_name': booking_data['patient_name'],
                'patient_email': booking_data['patient_email'],
                'patient_phone': booking_data['patient_phone'],
                'patient_age': booking_data['patient_age'],
                'doctor_name': booking_data['doctor_name'],
                'clinic': booking_data['clinic'],
                'department': booking_data['department'],
                'location': booking_data['location'],
                'hospital': booking_data['hospital'],
                'appointment_date': booking_data['appointment_date'],
                'session': booking_data['session'],
                'queue_number': queue_number,
                'special_notes': booking_data.get('special_notes', ''),
                'booking_time': datetime.now().isoformat(),
                'status': 'Confirmed',
                'type': 'Clinic Booking'
            }
            
            bookings = self._load_data(self.bookings_file)
            bookings.append(booking)
            self._save_data(self.bookings_file, bookings)
            
            return {
                'success': True,
                'booking_id': booking_id,
                'queue_number': queue_number,
                'message': f'Clinic appointment booked successfully. Queue number: {queue_number}'
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def generate_pharmacy_token(self, token_data):
        """Generate a pharmacy token"""
        try:
            token_id = str(uuid4())[:8].upper()
            token_number = f"PH{random.randint(1000, 9999)}"
            queue_position = random.randint(1, 15)
            estimated_time = queue_position * 3
            
            token = {
                'token_id': token_id,
                'token_number': token_number,
                'patient_name': token_data['patient_name'],
                'patient_email': token_data['patient_email'],
                'patient_phone': token_data['patient_phone'],
                'patient_age': token_data['patient_age'],
                'hospital': token_data['hospital'],
                'location': token_data['location'],
                'prescription_details': token_data['prescription_details'],
                'urgency_level': token_data.get('urgency_level', 'Normal'),
                'queue_position': queue_position,
                'estimated_time': estimated_time,
                'status': 'Pending',
                'created_time': datetime.now().isoformat(),
                'type': 'Pharmacy Token'
            }
            
            tokens = self._load_data(self.pharmacy_tokens_file)
            tokens.append(token)
            self._save_data(self.pharmacy_tokens_file, tokens)
            
            return {
                'success': True,
                'token_id': token_id,
                'token_number': token_number,
                'queue_position': queue_position,
                'estimated_time': estimated_time,
                'message': f'Pharmacy token generated successfully. Token number: {token_number}'
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def book_lab_test(self, lab_test_data):
        """Book a lab test"""
        try:
            booking_id = f"LAB{datetime.now().strftime('%Y%m%d%H%M%S')}"
            queue_number = random.randint(1, 30)
            
            lab_booking = {
                'booking_id': booking_id,
                'patient_name': lab_test_data['patient_name'],
                'patient_email': lab_test_data['patient_email'],
                'patient_phone': lab_test_data['patient_phone'],
                'patient_age': lab_test_data['patient_age'],
                'hospital': lab_test_data['hospital'],
                'location': lab_test_data['location'],
                'test_category': lab_test_data['test_category'],
                'selected_tests': lab_test_data['selected_tests'],
                'test_date': lab_test_data['test_date'],
                'time_slot': lab_test_data['time_slot'],
                'urgency_level': lab_test_data.get('urgency_level', 'Routine'),
                'requires_fasting': lab_test_data.get('requires_fasting', False),
                'queue_number': queue_number,
                'booking_time': datetime.now().isoformat(),
                'status': 'Confirmed',
                'type': 'Lab Test Booking'
            }
            
            lab_tests = self._load_data(self.lab_tests_file)
            lab_tests.append(lab_booking)
            self._save_data(self.lab_tests_file, lab_tests)
            
            return {
                'success': True,
                'booking_id': booking_id,
                'queue_number': queue_number,
                'message': f'Lab test appointment booked successfully. Queue number: {queue_number}'
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_patient_bookings(self, patient_email):
        """Get all bookings for a patient"""
        all_bookings = []
        
        # Clinic bookings
        clinic_bookings = self._load_data(self.bookings_file)
        clinic_bookings = [b for b in clinic_bookings if b.get('patient_email') == patient_email]
        all_bookings.extend(clinic_bookings)
        
        # Pharmacy tokens
        pharmacy_tokens = self._load_data(self.pharmacy_tokens_file)
        pharmacy_tokens = [t for t in pharmacy_tokens if t.get('patient_email') == patient_email]
        all_bookings.extend(pharmacy_tokens)
        
        # Lab tests
        lab_tests = self._load_data(self.lab_tests_file)
        lab_tests = [l for l in lab_tests if l.get('patient_email') == patient_email]
        all_bookings.extend(lab_tests)
        
        return all_bookings

# ============================================================================
# MAIN APPLICATION CLASS
# ============================================================================

class GovernmentHospitalTerminalApp:
    """Main terminal application for government hospital system"""
    
    def __init__(self):
        self.booking_manager = TerminalBookingManager()
        self.hospital_data = GovernmentHospitalData()
    
    def run(self):
        """Run the main application"""
        while True:
            self.show_main_menu()
            choice = get_choice("Select a service", [
                "🏥 Explore Hospitals",
                "👨‍⚕️ Clinic Booking", 
                "💊 Pharmacy Service",
                "🧪 Lab Tests",
                "📝 My Bookings",
                "🚨 Emergency Services",
                "❌ Exit"
            ])
            
            if choice == 0:
                self.explore_hospitals()
            elif choice == 1:
                self.clinic_booking()
            elif choice == 2:
                self.pharmacy_service()
            elif choice == 3:
                self.lab_tests()
            elif choice == 4:
                self.my_bookings()
            elif choice == 5:
                self.emergency_services()
            elif choice == 6:
                print_info("Thank you for using Government Hospital System!")
                break
    
    def show_main_menu(self):
        """Display main menu"""
        clear_screen()
        print_header("GOVERNMENT HOSPITAL SYSTEM - SRI LANKA")
        print("\n🎉 ALL SERVICES ARE FREE IN GOVERNMENT HOSPITALS 🎉")
        print("\n📊 System Information:")
        print(f"   • Locations Covered: {len(self.hospital_data.LOCATIONS)}")
        print(f"   • Medical Departments: {len(self.hospital_data.DEPARTMENTS)}")
        print(f"   • Free Healthcare for All Citizens")
        
        print("\n🚨 Emergency Contacts:")
        print("   • National Emergency: 1990")
        print("   • Ambulance Service: 110")
        print("   • Police Emergency: 119")
    
    def explore_hospitals(self):
        """Explore hospitals functionality"""
        clear_screen()
        print_header("EXPLORE GOVERNMENT HOSPITALS")
        
        # Location selection
        location_choice = get_choice("Select a location", self.hospital_data.LOCATIONS)
        selected_location = self.hospital_data.LOCATIONS[location_choice]
        
        print_section(f"Government Hospitals in {selected_location}")
        
        hospitals = self.hospital_data.GOVERNMENT_HOSPITALS[selected_location]
        for category, hospital_list in hospitals.items():
            print(f"\n🏥 {category} Hospitals:")
            for hospital in hospital_list:
                print(f"   • {hospital}")
                print(f"     📞 Emergency: 1990")
                print(f"     🆓 All services FREE")
        
        print_section(f"Available Medical Departments")
        for i, dept in enumerate(self.hospital_data.DEPARTMENTS, 1):
            print(f"{i:2d}. {dept}")
        
        wait_for_enter()
    
    def clinic_booking(self):
        """Clinic booking functionality"""
        clear_screen()
        print_header("CLINIC APPOINTMENT BOOKING")
        print("🆓 All consultations are FREE in government hospitals")
        
        # Patient information
        print_section("Patient Information")
        while True:
            patient_name = get_input("Patient Name")
            if validate_name(patient_name):
                break
            print_error("Invalid name format. Use only letters, spaces, and common punctuation.")
        
        while True:
            patient_email = get_input("Email Address")
            if validate_email(patient_email):
                break
            print_error("Invalid email format. Please enter a valid email address (e.g., user@example.com)")
        
        while True:
            patient_phone = get_input("Phone Number")
            if validate_phone(patient_phone):
                break
            print_error("Invalid phone number format. Please enter a valid Sri Lankan phone number (e.g., +94-77-1234567, 0771234567)")
        
        patient_age = get_number_input("Age", 1, 120)
        
        # Appointment details
        print_section("Appointment Details")
        location_choice = get_choice("Select Location", self.hospital_data.LOCATIONS)
        selected_location = self.hospital_data.LOCATIONS[location_choice]
        
        dept_choice = get_choice("Select Department", self.hospital_data.DEPARTMENTS)
        selected_department = self.hospital_data.DEPARTMENTS[dept_choice]
        
        # Doctor selection
        available_doctors = self.hospital_data.DOCTORS.get(selected_department, [])
        if not available_doctors:
            print_error("No doctors available for this department.")
            wait_for_enter()
            return
        
        doctor_choice = get_choice("Select Medical Officer", available_doctors)
        selected_doctor = available_doctors[doctor_choice]
        
        # Hospital selection
        hospitals = []
        for category, hospital_list in self.hospital_data.GOVERNMENT_HOSPITALS[selected_location].items():
            hospitals.extend(hospital_list)
        
        hospital_choice = get_choice("Select Hospital", hospitals)
        selected_hospital = hospitals[hospital_choice]
        
        # Date and session
        print("\nAppointment Date (YYYY-MM-DD format):")
        appointment_date = get_input("Enter date")
        
        session_choice = get_choice("Select Session", ["Morning (8:00 AM - 12:00 PM)", "Afternoon (1:00 PM - 5:00 PM)"])
        selected_session = "Morning" if session_choice == 0 else "Afternoon"
        
        special_notes = get_input("Special Notes (Optional)", required=False)
        
        # Book appointment
        booking_data = {
            'patient_name': patient_name,
            'patient_email': patient_email.lower(),
            'patient_phone': patient_phone,
            'patient_age': patient_age,
            'doctor_name': selected_doctor,
            'clinic': f"{selected_department} Clinic",
            'department': selected_department,
            'location': selected_location,
            'hospital': selected_hospital,
            'appointment_date': appointment_date,
            'session': selected_session,
            'special_notes': special_notes
        }
        
        result = self.booking_manager.book_clinic_appointment(booking_data)
        
        if result['success']:
            print_success(result['message'])
            print(f"\n📋 Booking Confirmation:")
            print(f"   • Booking ID: {result['booking_id']}")
            print(f"   • Patient: {patient_name}")
            print(f"   • Doctor: {selected_doctor}")
            print(f"   • Hospital: {selected_hospital}")
            print(f"   • Date: {appointment_date}")
            print(f"   • Session: {selected_session}")
            print(f"   • Queue Number: #{result['queue_number']}")
            print(f"   • Cost: FREE")
        else:
            print_error(f"Booking failed: {result['error']}")
        
        wait_for_enter()
    
    def pharmacy_service(self):
        """Pharmacy service functionality"""
        clear_screen()
        print_header("PHARMACY SERVICE")
        print("🆓 All essential medications are FREE in government hospitals")
        
        # Patient information
        print_section("Patient Information")
        while True:
            patient_name = get_input("Patient Name")
            if validate_name(patient_name):
                break
            print_error("Invalid name format. Use only letters, spaces, and common punctuation.")
        
        while True:
            patient_email = get_input("Email Address")
            if validate_email(patient_email):
                break
            print_error("Invalid email format. Please enter a valid email address (e.g., user@example.com)")
        
        while True:
            patient_phone = get_input("Phone Number")
            if validate_phone(patient_phone):
                break
            print_error("Invalid phone number format. Please enter a valid Sri Lankan phone number (e.g., +94-77-1234567, 0771234567)")
        
        patient_age = get_number_input("Age", 1, 120)
        
        # Hospital selection
        print_section("Hospital Details")
        location_choice = get_choice("Select Location", self.hospital_data.LOCATIONS)
        selected_location = self.hospital_data.LOCATIONS[location_choice]
        
        hospitals = []
        for category, hospital_list in self.hospital_data.GOVERNMENT_HOSPITALS[selected_location].items():
            hospitals.extend(hospital_list)
        
        hospital_choice = get_choice("Select Hospital", hospitals)
        selected_hospital = hospitals[hospital_choice]
        
        # Prescription method
        print_section("Prescription Details")
        method_choice = get_choice("Prescription Input Method", [
            "Text Input (Type prescription)",
            "Medicine Selection (Select from list)"
        ])
        
        if method_choice == 0:
            prescription_details = get_input("Enter prescription details")
        else:
            print("\nAvailable Medicines:")
            for i, medicine in enumerate(self.hospital_data.MEDICINES, 1):
                print(f"{i:2d}. {medicine}")
            
            selected_medicines = []
            while True:
                try:
                    choice = input(f"\nSelect medicine number (1-{len(self.hospital_data.MEDICINES)}) or 'done' to finish: ")
                    if choice.lower() == 'done':
                        break
                    choice = int(choice)
                    if 1 <= choice <= len(self.hospital_data.MEDICINES):
                        medicine = self.hospital_data.MEDICINES[choice - 1]
                        if medicine not in selected_medicines:
                            selected_medicines.append(medicine)
                            print(f"Added: {medicine}")
                        else:
                            print("Medicine already selected")
                    else:
                        print("Invalid choice")
                except ValueError:
                    print("Invalid input")
            
            prescription_details = "\n".join([f"• {med}" for med in selected_medicines])
        
        urgency_choice = get_choice("Urgency Level", ["Normal", "Urgent", "Emergency"])
        urgency_levels = ["Normal", "Urgent", "Emergency"]
        selected_urgency = urgency_levels[urgency_choice]
        
        # Generate token
        token_data = {
            'patient_name': patient_name,
            'patient_email': patient_email.lower(),
            'patient_phone': patient_phone,
            'patient_age': patient_age,
            'hospital': selected_hospital,
            'location': selected_location,
            'prescription_details': prescription_details,
            'urgency_level': selected_urgency
        }
        
        result = self.booking_manager.generate_pharmacy_token(token_data)
        
        if result['success']:
            print_success("Pharmacy token generated successfully!")
            print(f"\n🎫 Token Information:")
            print(f"   • Token Number: {result['token_number']}")
            print(f"   • Token ID: {result['token_id']}")
            print(f"   • Queue Position: #{result['queue_position']}")
            print(f"   • Estimated Wait: {result['estimated_time']} minutes")
            print(f"   • Status: Pending")
            print(f"   • Cost: FREE")
            
            print(f"\n💊 Prescription Details:")
            print(f"{prescription_details}")
            
            print(f"\n📋 Collection Instructions:")
            print(f"   1. Keep your token number safe: {result['token_number']}")
            print(f"   2. Visit the pharmacy at {selected_hospital}")
            print(f"   3. Listen for your token number to be called")
            print(f"   4. Bring valid ID for verification")
            print(f"   5. No payment required - all medicines are FREE")
        else:
            print_error(f"Token generation failed: {result['error']}")
        
        wait_for_enter()
    
    def lab_tests(self):
        """Lab tests functionality"""
        clear_screen()
        print_header("LABORATORY SERVICES")
        print("🆓 All laboratory tests are FREE in government hospitals")
        
        # Patient information
        print_section("Patient Information")
        while True:
            patient_name = get_input("Patient Name")
            if validate_name(patient_name):
                break
            print_error("Invalid name format. Use only letters, spaces, and common punctuation.")
        
        while True:
            patient_email = get_input("Email Address")
            if validate_email(patient_email):
                break
            print_error("Invalid email format. Please enter a valid email address (e.g., user@example.com)")
        
        while True:
            patient_phone = get_input("Phone Number")
            if validate_phone(patient_phone):
                break
            print_error("Invalid phone number format. Please enter a valid Sri Lankan phone number (e.g., +94-77-1234567, 0771234567)")
        
        patient_age = get_number_input("Age", 1, 120)
        
        # Hospital selection
        print_section("Hospital Details")
        location_choice = get_choice("Select Location", self.hospital_data.LOCATIONS)
        selected_location = self.hospital_data.LOCATIONS[location_choice]
        
        hospitals = []
        for category, hospital_list in self.hospital_data.GOVERNMENT_HOSPITALS[selected_location].items():
            hospitals.extend(hospital_list)
        
        hospital_choice = get_choice("Select Hospital", hospitals)
        selected_hospital = hospitals[hospital_choice]
        
        # Test category selection
        print_section("Lab Test Selection")
        test_categories = list(self.hospital_data.LAB_TESTS.keys())
        category_choice = get_choice("Select Test Category", test_categories)
        selected_category = test_categories[category_choice]
        
        # Test selection
        available_tests = self.hospital_data.LAB_TESTS[selected_category]
        print(f"\nAvailable {selected_category} Tests:")
        for i, test in enumerate(available_tests, 1):
            print(f"{i:2d}. {test}")
        
        selected_tests = []
        while True:
            try:
                choice = input(f"\nSelect test number (1-{len(available_tests)}) or 'done' to finish: ")
                if choice.lower() == 'done':
                    break
                choice = int(choice)
                if 1 <= choice <= len(available_tests):
                    test = available_tests[choice - 1]
                    if test not in selected_tests:
                        selected_tests.append(test)
                        print(f"Added: {test}")
                    else:
                        print("Test already selected")
                else:
                    print("Invalid choice")
            except ValueError:
                print("Invalid input")
        
        if not selected_tests:
            print_error("No tests selected.")
            wait_for_enter()
            return
        
        # Check for fasting requirements
        fasting_tests = ["Blood Sugar (Fasting)", "Lipid Profile", "Liver Function Test"]
        requires_fasting = any(test in selected_tests for test in fasting_tests)
        
        if requires_fasting:
            print_warning("Some selected tests require 8-12 hours of fasting before the test.")
        
        # Appointment scheduling
        print_section("Appointment Scheduling")
        test_date = get_input("Preferred Test Date (YYYY-MM-DD)")
        
        time_slots = [
            "Early Morning (7:00 AM - 9:00 AM)",
            "Morning (9:00 AM - 11:00 AM)",
            "Mid Morning (11:00 AM - 1:00 PM)",
            "Afternoon (2:00 PM - 4:00 PM)",
            "Late Afternoon (4:00 PM - 6:00 PM)"
        ]
        
        time_choice = get_choice("Select Time Slot", time_slots)
        selected_time_slot = time_slots[time_choice]
        
        urgency_choice = get_choice("Urgency Level", ["Routine", "Urgent", "Emergency"])
        urgency_levels = ["Routine", "Urgent", "Emergency"]
        selected_urgency = urgency_levels[urgency_choice]
        
        # Book lab test
        lab_test_data = {
            'patient_name': patient_name,
            'patient_email': patient_email.lower(),
            'patient_phone': patient_phone,
            'patient_age': patient_age,
            'hospital': selected_hospital,
            'location': selected_location,
            'test_category': selected_category,
            'selected_tests': selected_tests,
            'test_date': test_date,
            'time_slot': selected_time_slot,
            'urgency_level': selected_urgency,
            'requires_fasting': requires_fasting
        }
        
        result = self.booking_manager.book_lab_test(lab_test_data)
        
        if result['success']:
            print_success(result['message'])
            print(f"\n📋 Lab Test Confirmation:")
            print(f"   • Booking ID: {result['booking_id']}")
            print(f"   • Patient: {patient_name}")
            print(f"   • Hospital: {selected_hospital}")
            print(f"   • Test Date: {test_date}")
            print(f"   • Time Slot: {selected_time_slot}")
            print(f"   • Queue Number: #{result['queue_number']}")
            print(f"   • Cost: FREE")
            
            print(f"\n🧪 Selected Tests:")
            for test in selected_tests:
                print(f"   • {test}")
            
            if requires_fasting:
                print_warning("Fasting Required: 8-12 hours before test")
            
            print(f"\n📋 Important Instructions:")
            print(f"   1. Bring valid ID for verification")
            print(f"   2. Arrive 15 minutes early for registration")
            print(f"   3. Stay hydrated (unless fasting required)")
            print(f"   4. Lab results will be available in 24-48 hours")
            print(f"   5. No payment required - all tests are FREE")
        else:
            print_error(f"Lab test booking failed: {result['error']}")
        
        wait_for_enter()
    
    def my_bookings(self):
        """View patient bookings"""
        clear_screen()
        print_header("MY BOOKINGS & TOKENS")
        
        while True:
            patient_email = get_input("Enter your email address")
            if validate_email(patient_email):
                break
            print_error("Invalid email format. Please enter a valid email address (e.g., user@example.com)")
        
        bookings = self.booking_manager.get_patient_bookings(patient_email.lower())
        
        if not bookings:
            print_info("No bookings found for this email address.")
            wait_for_enter()
            return
        
        print_success(f"Found {len(bookings)} booking(s)")
        
        for i, booking in enumerate(bookings, 1):
            print(f"\n📋 Booking #{i}")
            print("-" * 40)
            print(f"Type: {booking.get('type', 'Unknown')}")
            print(f"ID: {booking.get('booking_id', booking.get('token_id', 'N/A'))}")
            print(f"Patient: {booking.get('patient_name')}")
            print(f"Status: {booking.get('status')}")
            
            if booking.get('type') == 'Clinic Booking':
                print(f"Doctor: {booking.get('doctor_name')}")
                print(f"Clinic: {booking.get('clinic')}")
                print(f"Date: {booking.get('appointment_date')}")
                print(f"Session: {booking.get('session')}")
                print(f"Queue: #{booking.get('queue_number')}")
            elif booking.get('type') == 'Pharmacy Token':
                print(f"Token Number: {booking.get('token_number')}")
                print(f"Queue Position: #{booking.get('queue_position')}")
                print(f"Estimated Time: {booking.get('estimated_time')} min")
                print(f"Urgency: {booking.get('urgency_level')}")
            elif booking.get('type') == 'Lab Test Booking':
                print(f"Test Category: {booking.get('test_category')}")
                print(f"Test Date: {booking.get('test_date')}")
                print(f"Time Slot: {booking.get('time_slot')}")
                print(f"Queue: #{booking.get('queue_number')}")
                if booking.get('requires_fasting'):
                    print("⚠️  Fasting Required: 8-12 hours before test")
            
            print(f"Hospital: {booking.get('hospital')}")
            print(f"Location: {booking.get('location')}")
            print(f"Cost: FREE")
        
        wait_for_enter()
    
    def emergency_services(self):
        """Emergency services information"""
        clear_screen()
        print_header("EMERGENCY MEDICAL SERVICES")
        
        print("🚨 FOR LIFE-THREATENING EMERGENCIES, CALL 1990 IMMEDIATELY 🚨")
        
        print_section("Emergency Contact Numbers")
        emergency_contacts = {
            "National Emergency": "1990",
            "Ambulance Service": "110",
            "Police Emergency": "119",
            "Fire & Rescue": "011-2422222",
            "National Hospital": "011-2691111",
            "Tourist Helpline": "1912"
        }
        
        for service, number in emergency_contacts.items():
            print(f"🚨 {service}: {number}")
        
        print_section("Emergency Hospitals by Location")
        for location in self.hospital_data.LOCATIONS:
            print(f"\n🏥 {location}:")
            hospitals = self.hospital_data.GOVERNMENT_HOSPITALS[location]
            for category, hospital_list in hospitals.items():
                for hospital in hospital_list:
                    print(f"   • {hospital}")
                    print(f"     📞 Emergency: 1990")
                    print(f"     🚑 24/7 Ambulance Service")
                    print(f"     🆓 All emergency services FREE")
        
        print_section("What to do in Emergency")
        print("1. Call 1990 for immediate medical emergency")
        print("2. Stay calm and provide clear information")
        print("3. Give location details clearly")
        print("4. Follow instructions from emergency operator")
        print("5. Visit nearest government hospital emergency department")
        print("6. Bring patient ID if available")
        
        print_info("All emergency medical treatment in government hospitals is completely FREE!")
        
        wait_for_enter()

# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """Main function to run the application"""
    try:
        app = GovernmentHospitalTerminalApp()
        app.run()
    except KeyboardInterrupt:
        print_info("\n\nApplication terminated by user. Goodbye!")
    except Exception as e:
        print_error(f"An unexpected error occurred: {e}")
        print_info("Please restart the application.")

if __name__ == "__main__":
    main()