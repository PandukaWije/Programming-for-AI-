"""
Government Hospital System - Consolidated Streamlit Application
Complete self-contained web interface for Sri Lankan government hospital clinic booking system
All backend logic and UI components integrated in a single file for simplified deployment
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta, time
import random
import warnings
import json
import os
from uuid import uuid4
import csv
import re
warnings.filterwarnings('ignore')

# Set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# ============================================================================
# STREAMLIT APP CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="Government Hospital System - Sri Lanka",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# VALIDATION FUNCTIONS
# ============================================================================

def validate_email(email):
    """Validate email format using regex"""
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(email_pattern, email) is not None

def validate_phone(phone):
    """Validate Sri Lankan phone number format"""
    # Accepts formats: +94XXXXXXXXX, 94XXXXXXXXX, 0XXXXXXXXX, XXXXXXXXXX
    phone_pattern = r'^(\+94|94|0)?[1-9][0-9]{8}$'
    return re.match(phone_pattern, phone) is not None

def validate_name(name):
    """Validate name using regex - only letters, spaces, and common punctuation"""
    name_pattern = r'^[a-zA-Z\s\.\'\-]{2,50}$'
    return re.match(name_pattern, name) is not None

def show_validation_error(field_name, message):
    """Show validation error message"""
    st.error(f"❌ {field_name}: {message}")

# ============================================================================
# CORE BOOKING MANAGEMENT SYSTEM
# ============================================================================

class SimpleBookingManager:
    """
    Government Hospital Booking Management System
    
    Simplified, self-contained booking management system that handles
    clinic appointments, pharmacy tokens, and patient records using
    file-based storage for data persistence.
    
    Features:
    - Clinic appointment booking and management
    - Pharmacy token generation and tracking
    - Patient record management
    - File-based JSON storage for persistence
    - Automatic queue number generation
    - Status tracking and cancellation support
    """
    
    def __init__(self, data_folder='hospital_data'):
        """Initialize booking manager with data persistence"""
        self.data_folder = data_folder
        self.bookings_file = os.path.join(data_folder, 'clinic_bookings.json')
        self.patients_file = os.path.join(data_folder, 'patients.csv')
        self.pharmacy_tokens_file = os.path.join(data_folder, 'pharmacy_tokens.json')
        self._initialize_files()
    
    def _initialize_files(self):
        """Initialize data files if they don't exist"""
        if not os.path.exists(self.data_folder):
            os.makedirs(self.data_folder)
        
        # Initialize bookings file
        if not os.path.exists(self.bookings_file):
            with open(self.bookings_file, 'w', encoding='utf-8') as f:
                json.dump([], f)
        
        # Initialize patients file
        if not os.path.exists(self.patients_file):
            df = pd.DataFrame(columns=['patient_name', 'patient_email', 'patient_phone', 
                                     'patient_age', 'total_bookings', 'last_visit', 'location_preference'])
            df.to_csv(self.patients_file, index=False, encoding='utf-8')
        
        # Initialize pharmacy tokens file
        if not os.path.exists(self.pharmacy_tokens_file):
            with open(self.pharmacy_tokens_file, 'w', encoding='utf-8') as f:
                json.dump([], f)
        
        # Initialize lab tests file
        self.lab_tests_file = os.path.join(self.data_folder, 'lab_test_bookings.json')
        if not os.path.exists(self.lab_tests_file):
            with open(self.lab_tests_file, 'w', encoding='utf-8') as f:
                json.dump([], f)
    
    def book_clinic_appointment(self, booking_data):
        """Book a clinic appointment"""
        try:
            # Generate booking ID and queue number
            booking_id = str(uuid4())[:8].upper()
            queue_number = self._get_next_queue_number(
                booking_data['doctor_id'], 
                booking_data['appointment_date'], 
                booking_data['session']
            )
            
            # Create booking record
            booking = {
                'booking_id': booking_id,
                'patient_name': booking_data['patient_name'],
                'patient_email': booking_data['patient_email'],
                'patient_phone': booking_data['patient_phone'],
                'patient_age': booking_data['patient_age'],
                'doctor_id': booking_data['doctor_id'],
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
            
            # Save booking
            with open(self.bookings_file, 'r', encoding='utf-8') as f:
                bookings = json.load(f)
            bookings.append(booking)
            with open(self.bookings_file, 'w', encoding='utf-8') as f:
                json.dump(bookings, f, indent=2, default=str, ensure_ascii=False)
            
            # Update patient records
            self._update_patient_record(booking_data)
            
            return {
                'success': True,
                'booking_id': booking_id,
                'queue_number': queue_number,
                'message': f'Clinic appointment booked successfully. Queue number: {queue_number}'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def _get_next_queue_number(self, doctor_id, appointment_date, session):
        """Get the next available queue number"""
        try:
            with open(self.bookings_file, 'r') as f:
                bookings = json.load(f)
            
            # Count existing bookings for this doctor, date, and session
            existing_count = sum(1 for b in bookings 
                               if b.get('doctor_id') == doctor_id 
                               and b.get('appointment_date', '').startswith(appointment_date)
                               and b.get('session') == session)
            
            return existing_count + 1
        except Exception:
            return 1
    
    def _update_patient_record(self, booking_data):
        """Update patient record"""
        try:
            if os.path.exists(self.patients_file):
                df = pd.read_csv(self.patients_file)
            else:
                df = pd.DataFrame(columns=['patient_name', 'patient_email', 'patient_phone', 
                                         'patient_age', 'total_bookings', 'last_visit', 'location_preference'])
            
            # Check if patient exists
            patient_exists = df['patient_email'] == booking_data['patient_email']
            
            if patient_exists.any():
                # Update existing patient
                df.loc[patient_exists, 'total_bookings'] += 1
                df.loc[patient_exists, 'last_visit'] = datetime.now().strftime('%Y-%m-%d')
                df.loc[patient_exists, 'location_preference'] = booking_data['location']
            else:
                # Add new patient
                new_patient = {
                    'patient_name': booking_data['patient_name'],
                    'patient_email': booking_data['patient_email'],
                    'patient_phone': booking_data['patient_phone'],
                    'patient_age': booking_data['patient_age'],
                    'total_bookings': 1,
                    'last_visit': datetime.now().strftime('%Y-%m-%d'),
                    'location_preference': booking_data['location']
                }
                df = pd.concat([df, pd.DataFrame([new_patient])], ignore_index=True)
            
            df.to_csv(self.patients_file, index=False)
        except Exception as e:
            print(f"Error updating patient record: {e}")
    
    def generate_pharmacy_token(self, token_data):
        """Generate a pharmacy token"""
        try:
            token_id = str(uuid4())[:8].upper()
            token_number = f"PH{random.randint(1000, 9999)}"
            
            # Calculate queue position and estimated time
            urgency_level = token_data.get('urgency_level', 'Normal')
            if urgency_level == "Emergency":
                queue_position = random.randint(1, 3)
            elif urgency_level == "Urgent":
                queue_position = random.randint(1, 8)
            else:
                queue_position = random.randint(1, 20)
            
            estimated_time = queue_position * 3  # 3 minutes per person
            
            # Create token record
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
                'prescription_method': token_data['prescription_method'],
                'prescribing_doctor': token_data.get('prescribing_doctor', ''),
                'urgency_level': urgency_level,
                'special_instructions': token_data.get('special_instructions', ''),
                'queue_position': queue_position,
                'estimated_time': estimated_time,
                'status': 'Pending',
                'created_time': datetime.now().isoformat(),
                'cost': 'FREE',
                'type': 'Pharmacy Token'
            }
            
            # Save token
            with open(self.pharmacy_tokens_file, 'r') as f:
                tokens = json.load(f)
            tokens.append(token)
            with open(self.pharmacy_tokens_file, 'w') as f:
                json.dump(tokens, f, indent=2, default=str)
            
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
        """Book a lab test appointment"""
        try:
            booking_id = f"LAB{datetime.now().strftime('%Y%m%d%H%M%S')}"
            queue_number = random.randint(1, 50)  # Simplified queue for lab tests
            
            # Create lab test booking record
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
                'prescribing_doctor': lab_test_data.get('prescribing_doctor', ''),
                'urgency_level': lab_test_data.get('urgency_level', 'Routine'),
                'special_instructions': lab_test_data.get('special_instructions', ''),
                'requires_fasting': lab_test_data.get('requires_fasting', False),
                'queue_number': queue_number,
                'booking_time': datetime.now().isoformat(),
                'status': 'Confirmed',
                'cost': 'FREE',
                'type': 'Lab Test Booking'
            }
            
            # Save lab test booking
            with open(self.lab_tests_file, 'r') as f:
                lab_tests = json.load(f)
            lab_tests.append(lab_booking)
            with open(self.lab_tests_file, 'w') as f:
                json.dump(lab_tests, f, indent=2, default=str)
            
            # Update patient records
            self._update_patient_record(lab_test_data)
            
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
        try:
            with open(self.bookings_file, 'r') as f:
                bookings = json.load(f)
            return [b for b in bookings if b.get('patient_email') == patient_email]
        except Exception:
            return []
    
    def get_patient_pharmacy_tokens(self, patient_email):
        """Get all pharmacy tokens for a patient"""
        try:
            with open(self.pharmacy_tokens_file, 'r') as f:
                tokens = json.load(f)
            return [t for t in tokens if t.get('patient_email') == patient_email]
        except Exception:
            return []
    
    def get_patient_lab_tests(self, patient_email):
        """Get all lab test bookings for a patient"""
        try:
            with open(self.lab_tests_file, 'r') as f:
                lab_tests = json.load(f)
            return [t for t in lab_tests if t.get('patient_email') == patient_email]
        except Exception:
            return []
    
    def cancel_booking(self, booking_id):
        """Cancel a booking"""
        try:
            with open(self.bookings_file, 'r') as f:
                bookings = json.load(f)
            
            for booking in bookings:
                if booking.get('booking_id') == booking_id:
                    booking['status'] = 'Cancelled'
                    
                    with open(self.bookings_file, 'w') as f:
                        json.dump(bookings, f, indent=2, default=str)
                    
                    return {'success': True, 'message': 'Booking cancelled successfully'}
            
            return {'success': False, 'error': 'Booking not found'}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def cancel_pharmacy_token(self, token_id):
        """Cancel a pharmacy token"""
        try:
            with open(self.pharmacy_tokens_file, 'r') as f:
                tokens = json.load(f)
            
            for token in tokens:
                if token.get('token_id') == token_id:
                    token['status'] = 'Cancelled'
                    
                    with open(self.pharmacy_tokens_file, 'w') as f:
                        json.dump(tokens, f, indent=2, default=str)
                    
                    return {'success': True, 'message': 'Pharmacy token cancelled successfully'}
            
            return {'success': False, 'error': 'Token not found'}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def cancel_lab_test(self, booking_id):
        """Cancel a lab test booking"""
        try:
            with open(self.lab_tests_file, 'r') as f:
                lab_tests = json.load(f)
            
            for lab_test in lab_tests:
                if lab_test.get('booking_id') == booking_id:
                    lab_test['status'] = 'Cancelled'
                    
                    with open(self.lab_tests_file, 'w') as f:
                        json.dump(lab_tests, f, indent=2, default=str)
                    
                    return {'success': True, 'message': 'Lab test booking cancelled successfully'}
            
            return {'success': False, 'error': 'Lab test booking not found'}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_all_bookings_data(self):
        """Get all bookings data for analytics"""
        try:
            all_data = []
            
            print(f"Debug: Current working directory: {os.getcwd()}")
            print(f"Debug: Bookings file path: {self.bookings_file}")
            print(f"Debug: Pharmacy tokens file path: {self.pharmacy_tokens_file}")
            print(f"Debug: Lab tests file path: {self.lab_tests_file}")
            
            # Get clinic bookings
            if os.path.exists(self.bookings_file):
                print(f"Debug: Loading clinic bookings from {self.bookings_file}")
                with open(self.bookings_file, 'r', encoding='utf-8') as f:
                    clinic_bookings = json.load(f)
                print(f"Debug: Loaded {len(clinic_bookings)} clinic bookings")
                for booking in clinic_bookings:
                    booking['service_type'] = 'Clinic Booking'
                    all_data.append(booking)
            else:
                print(f"Debug: Clinic bookings file not found: {self.bookings_file}")
            
            # Get pharmacy tokens
            if os.path.exists(self.pharmacy_tokens_file):
                print(f"Debug: Loading pharmacy tokens from {self.pharmacy_tokens_file}")
                with open(self.pharmacy_tokens_file, 'r', encoding='utf-8') as f:
                    pharmacy_tokens = json.load(f)
                print(f"Debug: Loaded {len(pharmacy_tokens)} pharmacy tokens")
                for token in pharmacy_tokens:
                    token['service_type'] = 'Pharmacy Token'
                    token['booking_time'] = token.get('created_time', datetime.now().isoformat())
                    all_data.append(token)
            else:
                print(f"Debug: Pharmacy tokens file not found: {self.pharmacy_tokens_file}")
            
            # Get lab tests
            if os.path.exists(self.lab_tests_file):
                print(f"Debug: Loading lab tests from {self.lab_tests_file}")
                with open(self.lab_tests_file, 'r', encoding='utf-8') as f:
                    lab_tests = json.load(f)
                print(f"Debug: Loaded {len(lab_tests)} lab tests")
                for lab_test in lab_tests:
                    lab_test['service_type'] = 'Lab Test'
                    all_data.append(lab_test)
            else:
                print(f"Debug: Lab tests file not found: {self.lab_tests_file}")
            
            print(f"Debug: Total records loaded: {len(all_data)}")
            return pd.DataFrame(all_data)
        except Exception as e:
            print(f"Error loading booking data: {e}")
            return pd.DataFrame()
    
    def get_patients_data(self):
        """Get patients data for geographic analysis"""
        try:
            if os.path.exists(self.patients_file):
                return pd.read_csv(self.patients_file)
            else:
                return pd.DataFrame()
        except Exception:
            return pd.DataFrame()

# ============================================================================
# ANALYTICS FUNCTIONS
# ============================================================================

def analyze_booking_trends(booking_manager):
    """Analyze booking trends and patterns"""
    df = booking_manager.get_all_bookings_data()
    
    print(f"Debug: DataFrame shape: {df.shape}")
    print(f"Debug: DataFrame columns: {df.columns.tolist()}")
    if not df.empty:
        print(f"Debug: Sample data: {df.head()}")
    
    if df.empty:
        return None
    
    # Convert booking_time to datetime
    df['booking_datetime'] = pd.to_datetime(df['booking_time'], errors='coerce')
    df['booking_date'] = df['booking_datetime'].dt.date
    df['booking_hour'] = df['booking_datetime'].dt.hour
    df['booking_day_name'] = df['booking_datetime'].dt.day_name()
    df['booking_month'] = df['booking_datetime'].dt.to_period('M')
    
    # Daily trends
    daily_trends = df.groupby(['booking_date', 'service_type']).size().reset_index(name='count')
    
    # Hourly patterns (peak hours)
    hourly_patterns = df.groupby(['booking_hour', 'service_type']).size().reset_index(name='count')
    
    # Weekly patterns
    weekly_patterns = df.groupby(['booking_day_name', 'service_type']).size().reset_index(name='count')
    
    # Monthly trends
    monthly_trends = df.groupby(['booking_month', 'service_type']).size().reset_index(name='count')
    
    return {
        'daily_trends': daily_trends,
        'hourly_patterns': hourly_patterns,
        'weekly_patterns': weekly_patterns,
        'monthly_trends': monthly_trends,
        'total_bookings': len(df),
        'service_distribution': df['service_type'].value_counts().to_dict()
    }

def analyze_geographic_distribution(booking_manager):
    """Analyze patient geographic distribution"""
    # Get all bookings data
    bookings_df = booking_manager.get_all_bookings_data()
    patients_df = booking_manager.get_patients_data()
    
    if bookings_df.empty:
        return None
    
    # Location-based analysis from bookings
    location_bookings = bookings_df.groupby(['location', 'service_type']).size().reset_index(name='booking_count')
    location_totals = bookings_df['location'].value_counts().reset_index()
    location_totals.columns = ['location', 'total_bookings']
    
    # Patient distribution analysis
    if not patients_df.empty and 'location_preference' in patients_df.columns:
        patient_locations = patients_df['location_preference'].value_counts().reset_index()
        patient_locations.columns = ['location', 'patient_count']
    else:
        patient_locations = pd.DataFrame()
    
    # Hospital utilization by location
    hospital_utilization = bookings_df.groupby(['location', 'hospital']).size().reset_index(name='utilization_count')
    
    return {
        'location_bookings': location_bookings,
        'location_totals': location_totals,
        'patient_locations': patient_locations,
        'hospital_utilization': hospital_utilization
    }

# ============================================================================
# DATA GENERATION SYSTEM
# ============================================================================

class GovernmentHospitalDataGenerator:
    """Generates synthetic government hospital data for Sri Lankan public healthcare system"""
    
    # Sri Lankan Government Hospitals by Location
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
    
    # Get all locations
    LOCATIONS = list(GOVERNMENT_HOSPITALS.keys())
    
    # Government Hospital Clinic Departments
    CLINIC_DEPARTMENTS = {
        'General Medicine': 'General medical consultations and primary care',
        'Cardiology': 'Heart and cardiovascular diseases',
        'Neurology': 'Brain and nervous system disorders',
        'Orthopedics': 'Bone, joint and muscle problems',
        'Pediatrics': 'Children\'s health and diseases',
        'Surgery': 'Surgical consultations and procedures',
        'Gynecology': 'Women\'s reproductive health',
        'ENT': 'Ear, Nose and Throat disorders',
        'Ophthalmology': 'Eye care and vision problems',
        'Dermatology': 'Skin conditions and diseases',
        'Psychiatry': 'Mental health and psychological disorders',
        'Emergency Medicine': '24/7 emergency medical care'
    }
    
    DEPARTMENTS = list(CLINIC_DEPARTMENTS.keys())
    
    # Clinic Session Structure
    CLINIC_SESSIONS = {
        'Morning': {'start': '08:00 AM', 'end': '12:00 PM', 'max_patients': 20},
        'Afternoon': {'start': '01:00 PM', 'end': '05:00 PM', 'max_patients': 20}
    }
    
    # Sri Lankan Medical Professionals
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
    
    @classmethod
    def generate_government_hospitals(cls):
        """Generate government hospital data"""
        data = []
        for location, categories in cls.GOVERNMENT_HOSPITALS.items():
            for category, hospitals in categories.items():
                for hospital in hospitals:
                    data.append({
                        'id': f"H{len(data)+1:03d}",
                        'name': hospital,
                        'location': location,
                        'category': category,
                        'type': 'Government Hospital',
                        'services': 'Free Medical Consultations, Free Diagnostic Tests, Free Emergency Care',
                        'emergency_services': True,
                        'ambulance_service': True,
                        'pharmacy': True,
                        'laboratory': True,
                        'contact': f"+94-{random.randint(10, 99)}-{random.randint(2000000, 2999999)}",
                        'emergency_hotline': '1990'
                    })
        return pd.DataFrame(data)
    
    @classmethod
    def generate_doctors_with_location(cls):
        """Generate doctor data with location assignments"""
        data = []
        for location in cls.LOCATIONS:
            for dept in cls.DEPARTMENTS:
                doctors = cls.DOCTORS.get(dept, [])
                # Assign 1-2 doctors per department per location
                selected_doctors = random.sample(doctors, min(2, len(doctors)))
                
                for doctor in selected_doctors:
                    # Assign to a random hospital in this location
                    available_hospitals = []
                    for category, hospitals in cls.GOVERNMENT_HOSPITALS[location].items():
                        available_hospitals.extend(hospitals)
                    
                    assigned_hospital = random.choice(available_hospitals)
                    
                    # Qualification based on department
                    if dept in ['Surgery', 'Orthopedics']:
                        qualification = f"MBBS, MS ({dept})"
                    elif dept in ['Cardiology', 'Neurology']:
                        qualification = f"MBBS, MD ({dept})"
                    else:
                        qualification = f"MBBS, MD ({dept})"
                    
                    data.append({
                        'id': f"D{len(data)+1:03d}",
                        'name': doctor,
                        'department': dept,
                        'clinic': f"{dept} Clinic",
                        'location': location,
                        'hospital': assigned_hospital,
                        'qualification': qualification,
                        'experience_years': random.randint(5, 25),
                        'rating': round(random.uniform(4.0, 5.0), 1),
                        'available_days': 'Monday to Friday',
                        'morning_session': random.choice([True, False]),
                        'afternoon_session': random.choice([True, False]),
                        'reviews_count': random.randint(50, 500),
                        'contact': f"+94-{random.randint(70, 77)}-{random.randint(1000000, 9999999)}",
                        'is_available': random.choice([True, True, True, False])  # 75% available
                    })
        return pd.DataFrame(data)

# ============================================================================
# DATA INITIALIZATION
# ============================================================================

@st.cache_data
def load_hospital_data():
    """Load and cache hospital data"""
    return {
        'hospitals': GovernmentHospitalDataGenerator.generate_government_hospitals(),
        'doctors': GovernmentHospitalDataGenerator.generate_doctors_with_location()
    }

# Initialize session state
if 'booking_manager' not in st.session_state:
    st.session_state.booking_manager = SimpleBookingManager()

if 'hospital_data' not in st.session_state:
    st.session_state.hospital_data = load_hospital_data()

# ============================================================================
# CUSTOM CSS STYLING
# ============================================================================

st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f4e79;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #2c3e50;
        text-align: center;
        margin-bottom: 2rem;
    }
    .hospital-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f4e79;
        margin-bottom: 1rem;
    }
    .doctor-card {
        background-color: #ffffff;
        padding: 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
        border-left: 4px solid #27ae60;
    }
    .free-service {
        background-color: #d5f4e6;
        border: 1px solid #27ae60;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
        text-align: center;
        font-weight: bold;
        color: #27ae60;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f4e79;
        color: white;
    }
    .emergency-box {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    .government-badge {
        background-color: #1f4e79;
        color: white;
        padding: 0.3rem 0.6rem;
        border-radius: 0.3rem;
        font-size: 0.8rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================

st.sidebar.title("🏥 Government Hospital Services")
st.sidebar.markdown('<div class="government-badge">FREE HEALTHCARE</div>', unsafe_allow_html=True)

# Service selection
service_type = st.sidebar.radio(
    "Select Required Service:",
    ["🏥 Explore Hospitals", "👨‍⚕️ Clinic Booking", "💊 Pharmacy Service", "🧪 Lab Tests", "📝 My Bookings", "📊 Analytics Dashboard", "🚨 Emergency Services"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 System Stats")
st.sidebar.metric("Government Hospitals", len(st.session_state.hospital_data['hospitals']))
st.sidebar.metric("Locations Covered", len(GovernmentHospitalDataGenerator.LOCATIONS))
st.sidebar.metric("Medical Officers", len(st.session_state.hospital_data['doctors']))
st.sidebar.metric("Free Clinics", len(GovernmentHospitalDataGenerator.DEPARTMENTS))

# Emergency contact
st.sidebar.markdown("---")
st.sidebar.markdown("### 🚨 Emergency Contacts")
st.sidebar.error("**National Emergency: 1990**")
st.sidebar.info("**Ambulance Service: 110**")
st.sidebar.info("**Police Emergency: 119**")

# ============================================================================
# MAIN APPLICATION PAGES
# ============================================================================

# PAGE: EXPLORE HOSPITALS
if service_type == "🏥 Explore Hospitals":
    st.markdown("<div class='main-header'>🏥 Government Hospital System</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub-header'>Sri Lankan Public Healthcare Network</div>", unsafe_allow_html=True)
    
    # Free healthcare banner
    st.markdown('<div class="free-service">🎉 ALL SERVICES ARE FREE IN GOVERNMENT HOSPITALS 🎉</div>', unsafe_allow_html=True)
    
    st.markdown("### 🏥 Find Government Hospitals by Location")
    
    # Location selection
    col1, col2 = st.columns(2)
    with col1:
        selected_location = st.selectbox(
            "Select Location:",
            GovernmentHospitalDataGenerator.LOCATIONS,
            help="Choose a location to view government hospitals"
        )
    
    with col2:
        hospital_category = st.selectbox(
            "Hospital Category:",
            ["All Categories", "Teaching", "District", "Provincial", "Base"]
        )
    
    # Get hospitals for selected location
    hospitals_in_location = st.session_state.hospital_data['hospitals'][
        st.session_state.hospital_data['hospitals']['location'] == selected_location
    ]
    
    if hospital_category != "All Categories":
        hospitals_in_location = hospitals_in_location[hospitals_in_location['category'] == hospital_category]
    
    # Display hospitals
    if not hospitals_in_location.empty:
        st.markdown(f"### 🏥 Government Hospitals in {selected_location}")
        
        for _, hospital in hospitals_in_location.iterrows():
            with st.expander(f"🏥 {hospital['name']} - {hospital['category']} Hospital"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**Hospital Information:**")
                    st.write(f"**Category:** {hospital['category']}")
                    st.write(f"**Location:** {hospital['location']}")
                    st.write(f"**Type:** {hospital['type']}")
                    st.write(f"**Contact:** {hospital['contact']}")
                    st.write(f"**Emergency:** {hospital['emergency_hotline']}")
                
                with col2:
                    st.markdown("**Available Services:**")
                    services = hospital['services'].split(', ')
                    for service in services:
                        st.markdown(f"✅ {service}")
                
                # Show doctors at this hospital
                hospital_doctors = st.session_state.hospital_data['doctors'][
                    st.session_state.hospital_data['doctors']['hospital'] == hospital['name']
                ]
                
                if not hospital_doctors.empty:
                    st.markdown("**Available Clinics:**")
                    clinics = hospital_doctors['clinic'].unique()
                    cols = st.columns(min(3, len(clinics)))
                    for i, clinic in enumerate(clinics):
                        with cols[i % 3]:
                            st.info(f"🏥 {clinic}")
    
    else:
        st.info(f"No {hospital_category.lower()} hospitals found in {selected_location}")
    
    # Hospital statistics
    st.markdown("### 📊 Hospital Distribution")
    
    # Create hospital category chart
    category_counts = st.session_state.hospital_data['hospitals'].groupby('category').size().reset_index(name='count')
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Category distribution
    ax1.pie(category_counts['count'], labels=category_counts['category'], autopct='%1.1f%%', 
            colors=['#1f4e79', '#27ae60', '#e74c3c', '#f39c12'])
    ax1.set_title('Hospitals by Category')
    
    # Location distribution
    location_counts = st.session_state.hospital_data['hospitals'].groupby('location').size()
    ax2.bar(location_counts.index, location_counts.values, color='#3498db')
    ax2.set_title('Hospitals by Location')
    ax2.set_xlabel('Location')
    ax2.set_ylabel('Number of Hospitals')
    plt.xticks(rotation=45)
    
    st.pyplot(fig)

# PAGE: CLINIC BOOKING
elif service_type == "👨‍⚕️ Clinic Booking":
    st.markdown("### 👨‍⚕️ Government Hospital Clinic Booking")
    st.markdown('<div class="free-service">All consultations are FREE in government hospitals</div>', unsafe_allow_html=True)
    
    # Booking form
    with st.form("clinic_booking_form"):
        st.markdown("#### Patient Information")
        col1, col2 = st.columns(2)
        
        with col1:
            patient_name = st.text_input("Patient Name *", placeholder="Enter full name")
            patient_email = st.text_input("Email Address *", placeholder="patient@email.com")
        
        with col2:
            patient_phone = st.text_input("Phone Number *", placeholder="+94-77-1234567")
            patient_age = st.number_input("Age *", min_value=1, max_value=120, value=30)
        
        # Real-time validation
        validation_errors = []
        if patient_name and not validate_name(patient_name):
            validation_errors.append("Invalid name format")
            show_validation_error("Full Name", "Name should contain only letters, spaces, and common punctuation")
        
        if patient_email and not validate_email(patient_email):
            validation_errors.append("Invalid email format")
            show_validation_error("Email", "Please enter a valid email address")
        
        if patient_phone and not validate_phone(patient_phone):
            validation_errors.append("Invalid phone format")
            show_validation_error("Phone Number", "Please enter a valid Sri Lankan phone number")
        
        st.markdown("#### Appointment Details")
        col1, col2 = st.columns(2)
        
        with col1:
            # Location selection
            booking_location = st.selectbox("Location *", GovernmentHospitalDataGenerator.LOCATIONS)
            
            # Department/Clinic selection
            department = st.selectbox("Clinic *", GovernmentHospitalDataGenerator.DEPARTMENTS)
        
        with col2:
            # Get doctors for selected location and department
            available_doctors = st.session_state.hospital_data['doctors'][
                (st.session_state.hospital_data['doctors']['location'] == booking_location) &
                (st.session_state.hospital_data['doctors']['department'] == department)
            ]
            
            selected_doctor_id = None
            session = None
            
            if not available_doctors.empty:
                doctor_options = {}
                for _, doctor in available_doctors.iterrows():
                    doctor_options[f"{doctor['name']} - {doctor['hospital']}"] = doctor['id']
                
                selected_doctor_key = st.selectbox("Medical Officer *", list(doctor_options.keys()))
                selected_doctor_id = doctor_options[selected_doctor_key]
                
                # Get selected doctor info
                selected_doctor_info = available_doctors[available_doctors['id'] == selected_doctor_id].iloc[0]
                
                # Show doctor information
                st.info(f"**Qualification:** {selected_doctor_info['qualification']}\\n\\n"
                       f"**Hospital:** {selected_doctor_info['hospital']}\\n\\n"
                       f"**Experience:** {selected_doctor_info['experience_years']} years")
                
                # Date selection
                min_date = datetime.now().date() + timedelta(days=1)
                max_date = datetime.now().date() + timedelta(days=30)
                
                appointment_date = st.date_input(
                    "Appointment Date *", 
                    value=min_date,
                    min_value=min_date, 
                    max_value=max_date
                )
                
                # Session selection
                available_sessions = []
                if selected_doctor_info['morning_session']:
                    available_sessions.append('Morning')
                if selected_doctor_info['afternoon_session']:
                    available_sessions.append('Afternoon')
                
                if available_sessions:
                    session = st.selectbox("Session *", available_sessions)
                    
                    # Show session info
                    session_info = GovernmentHospitalDataGenerator.CLINIC_SESSIONS[session]
                    st.info(f"**{session} Session:** {session_info['start']} - {session_info['end']}\\n\\n"
                           f"**Maximum Patients:** {session_info['max_patients']}")
                else:
                    st.error("No sessions available for this doctor")
            else:
                st.error(f"No medical officers available for {department} in {booking_location}")
                appointment_date = datetime.now().date() + timedelta(days=1)
        
        # Special notes
        special_notes = st.text_area("Special Notes (Optional)", placeholder="Any specific concerns or notes for the medical officer")
        
        # Submit button
        submitted = st.form_submit_button("🏥 Book Free Clinic Appointment")
        
        if submitted:
            # Comprehensive validation
            booking_validation_errors = []
            
            if not patient_name.strip():
                booking_validation_errors.append("Patient Name is required")
            if not patient_email.strip():
                booking_validation_errors.append("Email Address is required")
            if not patient_phone.strip():
                booking_validation_errors.append("Phone Number is required")
            if selected_doctor_id is None:
                booking_validation_errors.append("Please select a Medical Officer")
            if session is None:
                booking_validation_errors.append("Please select a Session")
            
            if booking_validation_errors or validation_errors:
                for error in booking_validation_errors:
                    st.error(f"❌ {error}")
            else:
                # Book appointment
                try:
                    booking_data = {
                        'patient_name': patient_name.strip(),
                        'patient_email': patient_email.strip().lower(),
                        'patient_phone': patient_phone.strip(),
                        'patient_age': patient_age,
                        'doctor_id': selected_doctor_id,
                        'doctor_name': selected_doctor_info['name'],
                        'clinic': selected_doctor_info['clinic'],
                        'department': department,
                        'location': booking_location,
                        'hospital': selected_doctor_info['hospital'],
                        'appointment_date': appointment_date.strftime('%Y-%m-%d'),
                        'session': session,
                        'special_notes': special_notes.strip()
                    }
                    
                    booking_result = st.session_state.booking_manager.book_clinic_appointment(booking_data)
                    
                    if booking_result['success']:
                        st.success(f"✅ {booking_result['message']}")
                         
                        st.info(f"**Booking ID:** {booking_result['booking_id']}\\n\\n"
                               f"**Queue Number:** {booking_result['queue_number']}\\n\\n"
                               f"**Location:** {booking_location}\\n\\n"
                               f"**Date:** {appointment_date}\\n\\n"
                               f"**Session:** {session}\\n\\n"
                               f"**Cost:** FREE (Government Hospital)")
                    else:
                        st.error(f"❌ Booking failed: {booking_result['error']}")
                except Exception as e:
                    st.error(f"❌ An error occurred while booking: {str(e)}")

# PAGE: PHARMACY SERVICE
elif service_type == "💊 Pharmacy Service":
    st.markdown("### 💊 Government Hospital Pharmacy Service")
    st.markdown('<div class="free-service">All essential medications are FREE in government hospitals</div>', unsafe_allow_html=True)
    
    # Location and Hospital selection outside form for dynamic updates
    st.markdown("#### Hospital Selection")
    col1, col2 = st.columns(2)
    
    with col1:
        pharmacy_location = st.selectbox(
            "Hospital Location *", 
            GovernmentHospitalDataGenerator.LOCATIONS, 
            key="pharmacy_location_select_main"
        )
    
    with col2:
        # Get hospitals for selected location
        hospitals_in_location = st.session_state.hospital_data['hospitals'][
            st.session_state.hospital_data['hospitals']['location'] == pharmacy_location
        ]
        hospital_options = [row['name'] for _, row in hospitals_in_location.iterrows()]
        
        if hospital_options:
            selected_hospital = st.selectbox(
                "Select Hospital *", 
                hospital_options, 
                key="pharmacy_hospital_select_main"
            )
        else:
            st.error(f"No hospitals found in {pharmacy_location}")
            selected_hospital = None
    
    # Pharmacy token generation form
    with st.form("pharmacy_token_form"):
        st.markdown("#### Patient Information")
        col1, col2 = st.columns(2)
        
        with col1:
            patient_name = st.text_input("Patient Name *", placeholder="Enter full name")
            patient_email = st.text_input("Email Address *", placeholder="patient@email.com")
        
        with col2:
            patient_phone = st.text_input("Phone Number *", placeholder="+94-77-1234567")
            patient_age = st.number_input("Age *", min_value=1, max_value=120, value=30)
        
        # Real-time validation for pharmacy form
        pharmacy_validation_errors = []
        if patient_name and not validate_name(patient_name):
            pharmacy_validation_errors.append("Invalid name format")
            show_validation_error("Full Name", "Name should contain only letters, spaces, and common punctuation")
        
        if patient_email and not validate_email(patient_email):
            pharmacy_validation_errors.append("Invalid email format")
            show_validation_error("Email", "Please enter a valid email address")
        
        if patient_phone and not validate_phone(patient_phone):
            pharmacy_validation_errors.append("Invalid phone format")
            show_validation_error("Phone Number", "Please enter a valid Sri Lankan phone number")
        
        st.markdown("#### Prescription Details")
        col1, col2 = st.columns(2)
        
        with col1:
            # Display selected location and hospital (read-only in form)
            st.info(f"**Selected Location:** {pharmacy_location}")
            st.info(f"**Selected Hospital:** {selected_hospital if selected_hospital else 'None selected'}")
            
            # Prescription input method
            prescription_method = st.radio(
                "Prescription Input Method *",
                ["📝 Text Input", "📋 Medicine Selection"],
                key="pharmacy_prescription_method"
            )
        
        with col2:
            # Get doctors for selected hospital and location (use values from outside form)
            available_doctors = st.session_state.hospital_data['doctors'][
                (st.session_state.hospital_data['doctors']['location'] == pharmacy_location) &
                (st.session_state.hospital_data['doctors']['hospital'] == selected_hospital)
            ] if selected_hospital else pd.DataFrame()
            
            # Doctor/Prescription source
            if not available_doctors.empty:
                doctor_options = ["Select Doctor (Optional)"] + [f"Dr. {doctor['name']}" for _, doctor in available_doctors.iterrows()]
                selected_prescribing_doctor = st.selectbox("Prescribing Doctor", doctor_options, key="pharmacy_doctor_select")
                prescribing_doctor = selected_prescribing_doctor if selected_prescribing_doctor != "Select Doctor (Optional)" else ""
            else:
                prescribing_doctor = st.text_input("Prescribing Doctor", placeholder="Dr. Name (Optional)", key="pharmacy_doctor_text")
        
        # Prescription details based on method
        if prescription_method == "📝 Text Input":
            st.markdown("#### Prescription (Text Format)")
            prescription_text = st.text_area(
                "Enter Prescription Details *",
                placeholder="Enter medicines prescribed by your doctor:\\n\\nExample:\\n- Paracetamol 500mg - 2 tablets twice daily\\n- Amoxicillin 250mg - 1 capsule three times daily\\n- Vitamin C 100mg - 1 tablet daily",
                height=150
            )
            prescription_details = prescription_text
        else:
            st.markdown("#### Medicine Selection")
            
            # Common government hospital medicines
            available_medicines = {
                "Paracetamol 500mg": "Pain relief and fever reduction",
                "Amoxicillin 250mg": "Antibiotic for bacterial infections", 
                "Amoxicillin 500mg": "Antibiotic for bacterial infections",
                "Aspirin 75mg": "Blood thinner and pain relief",
                "Metformin 500mg": "Diabetes management",
                "Atorvastatin 20mg": "Cholesterol management",
                "Amlodipine 5mg": "Blood pressure control",
                "Omeprazole 20mg": "Acid reflux treatment",
                "Salbutamol Inhaler": "Asthma and breathing problems",
                "Vitamin B Complex": "Nutritional supplement",
                "Iron Tablets": "Iron deficiency treatment",
                "ORS Packets": "Dehydration treatment"
            }
            
            selected_medicines = st.multiselect(
                "Select Medicines *",
                options=list(available_medicines.keys()),
                help="Select the medicines prescribed by your doctor",
                key="pharmacy_selected_medicines"
            )
            
            # Dosage and instructions for selected medicines
            medicine_instructions = []
            if selected_medicines:
                st.markdown("#### Dosage Instructions")
                for medicine in selected_medicines:
                    col1, col2 = st.columns(2)
                    with col1:
                        dosage = st.text_input(
                            f"Dosage for {medicine}",
                            placeholder="e.g., 1 tablet twice daily",
                            key=f"dosage_{medicine}"
                        )
                    with col2:
                        duration = st.text_input(
                            f"Duration for {medicine}",
                            placeholder="e.g., 7 days",
                            key=f"duration_{medicine}"
                        )
                    
                    if dosage and duration:
                        medicine_instructions.append(f"{medicine} - {dosage} for {duration}")
            
            prescription_details = "\\n".join(medicine_instructions) if medicine_instructions else ""
        
        # Additional information
        st.markdown("#### Additional Information")
        urgency_level = st.selectbox(
            "Urgency Level",
            ["Normal", "Urgent", "Emergency"],
            help="Select urgency level for medicine collection",
            key="pharmacy_urgency_level"
        )
        
        special_instructions = st.text_area(
            "Special Instructions (Optional)",
            placeholder="Any special handling requirements or additional notes",
            key="pharmacy_special_instructions"
        )
        
        # Submit button
        submitted = st.form_submit_button("🎫 Generate Pharmacy Token")
        
        # Validation before submission
        if submitted and not selected_hospital:
            st.error("❌ Please select a hospital before generating token")
            submitted = False
        
        if submitted:
            # Validation
            token_validation_errors = []
            
            if not patient_name.strip():
                token_validation_errors.append("Patient Name is required")
            if not patient_email.strip():
                token_validation_errors.append("Email Address is required")
            if not patient_phone.strip():
                token_validation_errors.append("Phone Number is required")
            if not prescription_details.strip():
                token_validation_errors.append("Prescription details are required")
            
            if token_validation_errors or pharmacy_validation_errors:
                for error in token_validation_errors:
                    st.error(f"❌ {error}")
            else:
                # Generate pharmacy token
                try:
                    token_data = {
                        'patient_name': patient_name.strip(),
                        'patient_email': patient_email.strip().lower(),
                        'patient_phone': patient_phone.strip(),
                        'patient_age': patient_age,
                        'hospital': selected_hospital,
                        'location': pharmacy_location,
                        'prescription_details': prescription_details.strip(),
                        'prescription_method': prescription_method,
                        'prescribing_doctor': prescribing_doctor.strip(),
                        'urgency_level': urgency_level,
                        'special_instructions': special_instructions.strip()
                    }
                    
                    token_result = st.session_state.booking_manager.generate_pharmacy_token(token_data)
                    
                    if token_result['success']:
                        st.success("✅ Pharmacy token generated successfully!")
                         
                        
                        # Display token information
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.markdown("#### 🎫 Token Information")
                            st.info(f"**Token Number:** {token_result['token_number']}\\n\\n"
                                   f"**Token ID:** {token_result['token_id']}\\n\\n"
                                   f"**Queue Position:** #{token_result['queue_position']}\\n\\n"
                                   f"**Estimated Wait:** {token_result['estimated_time']} minutes\\n\\n"
                                   f"**Status:** Pending\\n\\n"
                                   f"**Cost:** FREE")
                        
                        with col2:
                            st.markdown("#### 📋 Prescription Summary")
                            st.info(f"**Patient:** {patient_name.strip()}\\n\\n"
                                   f"**Hospital:** {selected_hospital}\\n\\n"
                                   f"**Location:** {pharmacy_location}\\n\\n"
                                   f"**Urgency:** {urgency_level}\\n\\n"
                                   f"**Method:** {prescription_method}")
                        
                        # Prescription details
                        st.markdown("#### 💊 Prescription Details")
                        st.text_area("Medicines Prescribed:", value=prescription_details, height=100, disabled=True)
                        
                        if special_instructions.strip():
                            st.markdown("#### ⚠️ Special Instructions")
                            st.warning(special_instructions.strip())
                        
                        # Instructions for collection
                        st.markdown("#### 📋 Collection Instructions")
                        st.markdown(f"""
                        **Please follow these steps to collect your medicines:**
                        
                        1. 🎫 **Keep your token number safe:** `{token_result['token_number']}`
                        2. 🏥 **Visit the pharmacy** at **{selected_hospital}**
                        3. 🔊 **Listen for your token number** to be called
                        4. 🆔 **Bring valid ID** for verification
                        5. 💳 **No payment required** - all medicines are FREE
                        6. ⏰ **Estimated waiting time:** {token_result['estimated_time']} minutes
                        
                        **Emergency Contact:** Hospital Reception
                        """)
                    else:
                        st.error(f"❌ Token generation failed: {token_result['error']}")
                        
                except Exception as e:
                    st.error(f"❌ An error occurred while generating token: {str(e)}")
    
    # Information about pharmacy services
    st.markdown("---")
    st.markdown("### 💊 About Government Hospital Pharmacy")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🆓 Free Medicines Available")
        st.markdown("""
        - Essential medicines for common conditions
        - Chronic disease medications
        - Emergency medicines
        - Pediatric formulations
        - Basic vitamins and supplements
        - First aid supplies
        """)
    
    with col2:
        st.markdown("#### ⏰ Operating Hours")
        st.markdown("""
        - **Monday - Friday:** 8:00 AM - 5:00 PM
        - **Saturday:** 8:00 AM - 1:00 PM
        - **Sunday:** Emergency only
        - **24/7 Emergency Pharmacy:** Available at Teaching Hospitals
        """)
    
    st.info("💡 **Note:** All essential medicines are provided free of charge in government hospitals. "
           "Please bring a valid prescription from a registered medical officer.")

# PAGE: LAB TESTS
elif service_type == "🧪 Lab Tests":
    st.markdown("### 🧪 Government Hospital Laboratory Services")
    st.markdown('<div class="free-service">All laboratory tests are FREE in government hospitals</div>', unsafe_allow_html=True)
    
    # Location and Hospital selection outside form for dynamic updates
    st.markdown("#### Hospital Selection")
    col1, col2 = st.columns(2)
    
    with col1:
        lab_location = st.selectbox(
            "Hospital Location *", 
            GovernmentHospitalDataGenerator.LOCATIONS, 
            key="lab_location_select_main"
        )
    
    with col2:
        # Get hospitals for selected location
        hospitals_in_location = st.session_state.hospital_data['hospitals'][
            st.session_state.hospital_data['hospitals']['location'] == lab_location
        ]
        hospital_options = [row['name'] for _, row in hospitals_in_location.iterrows()]
        
        if hospital_options:
            selected_hospital = st.selectbox(
                "Select Hospital *", 
                hospital_options, 
                key="lab_hospital_select_main"
            )
        else:
            st.error(f"No hospitals found in {lab_location}")
            selected_hospital = None
    
    # Lab test booking form
    with st.form("lab_test_booking_form"):
        st.markdown("#### Patient Information")
        col1, col2 = st.columns(2)
        
        with col1:
            patient_name = st.text_input("Patient Name *", placeholder="Enter full name")
            patient_email = st.text_input("Email Address *", placeholder="patient@email.com")
        
        with col2:
            patient_phone = st.text_input("Phone Number *", placeholder="+94-77-1234567")
            patient_age = st.number_input("Age *", min_value=1, max_value=120, value=30)
        
        # Real-time validation for lab form
        lab_validation_errors = []
        if patient_name and not validate_name(patient_name):
            lab_validation_errors.append("Invalid name format")
            show_validation_error("Full Name", "Name should contain only letters, spaces, and common punctuation")
        
        if patient_email and not validate_email(patient_email):
            lab_validation_errors.append("Invalid email format")
            show_validation_error("Email", "Please enter a valid email address")
        
        if patient_phone and not validate_phone(patient_phone):
            lab_validation_errors.append("Invalid phone format")
            show_validation_error("Phone Number", "Please enter a valid Sri Lankan phone number")
        
        st.markdown("#### Lab Test Details")
        col1, col2 = st.columns(2)
        
        with col1:
            # Display selected location and hospital (read-only in form)
            st.info(f"**Selected Location:** {lab_location}")
            st.info(f"**Selected Hospital:** {selected_hospital if selected_hospital else 'None selected'}")
            
            # Test category selection
            test_categories = [
                "🩸 Blood Tests",
                "🧬 Biochemistry",
                "🦠 Microbiology", 
                "📊 Hematology",
                "🫀 Cardiology Tests",
                "🧪 Clinical Chemistry",
                "💉 Immunology",
                "🔬 Pathology"
            ]
            test_category = st.selectbox("Test Category *", test_categories, key="lab_test_category")
        
        with col2:
            # Common lab tests based on category
            lab_tests = {
                "🩸 Blood Tests": [
                    "Full Blood Count (FBC)",
                    "Blood Sugar (Fasting)",
                    "Blood Sugar (Random)",
                    "HbA1c (Diabetes)",
                    "Blood Grouping & Rh"
                ],
                "🧬 Biochemistry": [
                    "Liver Function Test",
                    "Kidney Function Test", 
                    "Lipid Profile",
                    "Thyroid Function Test",
                    "Serum Electrolytes"
                ],
                "🦠 Microbiology": [
                    "Urine Culture",
                    "Blood Culture",
                    "Stool Culture",
                    "Sputum Culture",
                    "Wound Swab Culture"
                ],
                "📊 Hematology": [
                    "ESR (Erythrocyte Sedimentation Rate)",
                    "Bleeding Time",
                    "Clotting Time",
                    "Platelet Count",
                    "Hemoglobin Electrophoresis"
                ],
                "🫀 Cardiology Tests": [
                    "ECG (Electrocardiogram)",
                    "Cardiac Enzymes",
                    "Troponin Test",
                    "BNP Test",
                    "D-Dimer"
                ],
                "🧪 Clinical Chemistry": [
                    "Serum Creatinine",
                    "Blood Urea",
                    "Serum Protein",
                    "Albumin",
                    "Bilirubin"
                ],
                "💉 Immunology": [
                    "HIV Test",
                    "Hepatitis B Surface Antigen",
                    "Hepatitis C Antibody",
                    "VDRL (Syphilis)",
                    "Dengue Antigen/Antibody"
                ],
                "🔬 Pathology": [
                    "Pap Smear",
                    "Biopsy Examination",
                    "Fine Needle Aspiration",
                    "Histopathology",
                    "Cytology"
                ]
            }
            
            # Test selection based on category
            selected_tests = st.multiselect(
                "Select Lab Tests *",
                options=lab_tests.get(test_category, []),
                help="Select one or more tests as prescribed by your doctor",
                key="lab_selected_tests"
            )
            
            # Prescription requirement
            has_prescription = st.radio(
                "Do you have a doctor's prescription? *",
                ["Yes - I have a prescription", "No - Walk-in request"],
                help="Some tests require a doctor's prescription",
                key="lab_has_prescription"
            )
            
            if has_prescription == "Yes - I have a prescription":
                # Get doctors for selected hospital and location (use values from outside form)
                available_doctors = st.session_state.hospital_data['doctors'][
                    (st.session_state.hospital_data['doctors']['location'] == lab_location) &
                    (st.session_state.hospital_data['doctors']['hospital'] == selected_hospital)
                ] if selected_hospital else pd.DataFrame()
                
                if not available_doctors.empty:
                    doctor_options = ["Select Prescribing Doctor *"] + [f"Dr. {doctor['name']} ({doctor['department']})" for _, doctor in available_doctors.iterrows()]
                    selected_prescribing_doctor = st.selectbox("Prescribing Doctor *", doctor_options, key="lab_doctor_select")
                    prescribing_doctor = selected_prescribing_doctor if selected_prescribing_doctor != "Select Prescribing Doctor *" else ""
                else:
                    prescribing_doctor = st.text_input("Prescribing Doctor *", placeholder="Dr. Name", key="lab_doctor_text")
                
                prescription_date = st.date_input(
                    "Prescription Date *",
                    value=datetime.now().date(),
                    max_value=datetime.now().date(),
                    key="lab_prescription_date"
                )
            else:
                prescribing_doctor = "Walk-in Request"
                prescription_date = datetime.now().date()
        
        st.markdown("#### Appointment Scheduling")
        col1, col2 = st.columns(2)
        
        with col1:
            # Test date selection
            min_date = datetime.now().date() + timedelta(days=1)
            max_date = datetime.now().date() + timedelta(days=14)  # Lab tests usually scheduled within 2 weeks
            
            test_date = st.date_input(
                "Preferred Test Date *",
                value=min_date,
                min_value=min_date,
                max_value=max_date,
                key="lab_test_date"
            )
            
            # Time slot selection
            time_slots = [
                "🌅 Early Morning (7:00 AM - 9:00 AM)",
                "🌄 Morning (9:00 AM - 11:00 AM)", 
                "🕐 Mid Morning (11:00 AM - 1:00 PM)",
                "🌇 Afternoon (2:00 PM - 4:00 PM)",
                "🌆 Late Afternoon (4:00 PM - 6:00 PM)"
            ]
            preferred_time = st.selectbox("Preferred Time Slot *", time_slots, key="lab_time_slot")
        
        with col2:
            # Fasting requirement info
            fasting_tests = ["Blood Sugar (Fasting)", "Lipid Profile", "Liver Function Test"]
            requires_fasting = any(test in selected_tests for test in fasting_tests if selected_tests)
            
            if requires_fasting:
                st.warning("⚠️ **Fasting Required**\n\nSome selected tests require 8-12 hours of fasting before the test.")
            
            # Urgency level
            urgency_level = st.selectbox(
                "Urgency Level",
                ["Routine", "Urgent", "Emergency"],
                help="Emergency tests may be processed immediately",
                key="lab_urgency_level"
            )
            
            # Patient preparation instructions
            st.markdown("#### 📋 Preparation Instructions")
            if requires_fasting:
                st.info("🍽️ **Fasting:** No food or drinks (except water) for 8-12 hours before test")
            st.info("💧 **Hydration:** Drink plenty of water unless instructed otherwise")
            st.info("💊 **Medications:** Continue regular medications unless doctor advises otherwise")
        
        # Special instructions
        special_instructions = st.text_area(
            "Special Instructions/Medical History (Optional)",
            placeholder="Any allergies, current medications, or special medical conditions the lab should know about"
        )
        
        # Submit button
        submitted = st.form_submit_button("🧪 Book Free Lab Test")
        
        # Validation before submission
        if submitted and not selected_hospital:
            st.error("❌ Please select a hospital before booking")
            submitted = False
        
        if submitted:
            # Comprehensive validation
            lab_booking_validation_errors = []
            
            if not patient_name.strip():
                lab_booking_validation_errors.append("Patient Name is required")
            if not patient_email.strip():
                lab_booking_validation_errors.append("Email Address is required")
            if not patient_phone.strip():
                lab_booking_validation_errors.append("Phone Number is required")
            if not selected_tests:
                lab_booking_validation_errors.append("Please select at least one lab test")
            if has_prescription == "Yes - I have a prescription" and (not prescribing_doctor.strip() or prescribing_doctor == "Select Prescribing Doctor *"):
                lab_booking_validation_errors.append("Prescribing Doctor selection is required")
            
            if lab_booking_validation_errors or lab_validation_errors:
                for error in lab_booking_validation_errors:
                    st.error(f"❌ {error}")
            else:
                # Book lab test
                try:
                    lab_test_data = {
                        'patient_name': patient_name.strip(),
                        'patient_email': patient_email.strip().lower(),
                        'patient_phone': patient_phone.strip(),
                        'patient_age': patient_age,
                        'hospital': selected_hospital,
                        'location': lab_location,
                        'test_category': test_category,
                        'selected_tests': selected_tests,
                        'test_date': test_date.strftime('%Y-%m-%d'),
                        'time_slot': preferred_time,
                        'prescribing_doctor': prescribing_doctor.strip() if has_prescription == "Yes - I have a prescription" else "Walk-in Request",
                        'urgency_level': urgency_level,
                        'special_instructions': special_instructions.strip(),
                        'requires_fasting': requires_fasting
                    }
                    
                    booking_result = st.session_state.booking_manager.book_lab_test(lab_test_data)
                    
                    if booking_result['success']:
                        st.success(f"✅ {booking_result['message']}")
                        st.balloons()
                        
                        # Display booking confirmation
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.info(f"**Booking ID:** {booking_result['booking_id']}\n\n"
                                   f"**Patient:** {patient_name.strip()}\n\n"
                                   f"**Hospital:** {selected_hospital}\n\n"
                                   f"**Location:** {lab_location}\n\n"
                                   f"**Test Date:** {test_date}\n\n"
                                   f"**Time Slot:** {preferred_time}\n\n"
                                   f"**Cost:** FREE")
                        
                        with col2:
                            st.markdown("**📋 Selected Tests:**")
                            for test in selected_tests:
                                st.write(f"✅ {test}")
                            
                            if requires_fasting:
                                st.warning("⚠️ **Fasting Required:** 8-12 hours before test")
                            
                            st.write(f"**Urgency:** {urgency_level}")
                            st.write(f"**Prescription:** {prescribing_doctor if has_prescription == 'Yes - I have a prescription' else 'Walk-in Request'}")
                        
                        # Important instructions
                        st.markdown("#### 📋 Important Instructions")
                        st.markdown(f"""
                        **Please follow these instructions:**
                        
                        1. 🆔 **Bring valid ID** for verification
                        2. 📄 **Bring prescription** (if applicable)
                        3. ⏰ **Arrive 15 minutes early** for registration
                        4. 💧 **Stay hydrated** (unless fasting required)
                        5. 💊 **Continue medications** unless advised otherwise
                        6. 🩸 **Lab results** will be available in 24-48 hours
                        7. 💳 **No payment required** - all tests are FREE
                        
                        **Emergency Contact:** {selected_hospital} Laboratory Department
                        """)
                        
                        if special_instructions.strip():
                            st.markdown("#### ⚠️ Special Instructions")
                            st.warning(special_instructions.strip())
                    else:
                        st.error(f"❌ Lab test booking failed: {booking_result['error']}")
                    
                except Exception as e:
                    st.error(f"❌ An error occurred while booking: {str(e)}")
    
    # Information about laboratory services
    st.markdown("---")
    st.markdown("### 🧪 About Government Hospital Laboratory Services")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### 🆓 Free Services")
        st.markdown("""
        - All routine blood tests
        - Biochemistry panels
        - Microbiology cultures  
        - Pathology examinations
        - Emergency lab tests
        - Specialized investigations
        """)
    
    with col2:
        st.markdown("#### ⏰ Operating Hours")
        st.markdown("""
        - **Monday - Friday:** 7:00 AM - 6:00 PM
        - **Saturday:** 7:00 AM - 2:00 PM  
        - **Sunday:** Emergency only
        - **24/7 Emergency Lab:** Teaching Hospitals
        - **Report Collection:** 2:00 PM onwards
        """)
    
    with col3:
        st.markdown("#### 📊 Report Timeline")
        st.markdown("""
        - **Routine Tests:** 24 hours
        - **Culture Tests:** 3-5 days
        - **Pathology:** 5-7 days
        - **Emergency Tests:** 2-4 hours
        - **Complex Tests:** 7-14 days
        """)
    
    st.info("💡 **Note:** All laboratory tests are provided free of charge in government hospitals. "
           "Please bring a valid prescription for specialized tests and follow preparation instructions carefully.")

# PAGE: MY BOOKINGS
elif service_type == "📝 My Bookings":
    st.markdown("### 📝 My Government Hospital Bookings & Tokens")
    
    # Patient email input
    patient_email = st.text_input("Enter your email to view bookings:", placeholder="patient@email.com")
    
    if patient_email:
        # Create tabs for different types of bookings
        tab1, tab2, tab3 = st.tabs(["🏥 Clinic Bookings", "💊 Pharmacy Tokens", "🧪 Lab Tests"])
        
        with tab1:
            # Get patient clinic bookings
            bookings = st.session_state.booking_manager.get_patient_bookings(patient_email)
            
            if bookings:
                st.success(f"Found {len(bookings)} clinic booking(s)")
                
                for booking in bookings:
                    status_color = "🟢" if booking['status'] == 'Confirmed' else "🔴"
                    
                    with st.expander(f"{status_color} {booking['booking_id']} - {booking['doctor_name']}"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write(f"**Patient:** {booking['patient_name']}")
                            st.write(f"**Medical Officer:** {booking['doctor_name']}")
                            st.write(f"**Clinic:** {booking['clinic']}")
                            st.write(f"**Hospital:** {booking['hospital']}")
                            st.write(f"**Location:** {booking['location']}")
                        
                        with col2:
                            st.write(f"**Date:** {booking['appointment_date']}")
                            st.write(f"**Session:** {booking['session']}")
                            st.write(f"**Queue Number:** #{booking['queue_number']}")
                            st.write(f"**Status:** {booking['status']}")
                            st.write(f"**Cost:** FREE")
                        
                        if booking['special_notes']:
                            st.write(f"**Notes:** {booking['special_notes']}")
                        
                        # Cancel button
                        if booking['status'] == 'Confirmed':
                            if st.button(f"Cancel Booking {booking['booking_id']}", key=f"cancel_booking_{booking['booking_id']}"):
                                cancel_result = st.session_state.booking_manager.cancel_booking(booking['booking_id'])
                                if cancel_result['success']:
                                    st.success("Booking cancelled successfully")
                                    st.rerun()
                                else:
                                    st.error(f"Cancellation failed: {cancel_result['error']}")
            else:
                st.info("No clinic bookings found for this email address")
        
        with tab2:
            # Get patient pharmacy tokens
            pharmacy_tokens = st.session_state.booking_manager.get_patient_pharmacy_tokens(patient_email)
            
            if pharmacy_tokens:
                st.success(f"Found {len(pharmacy_tokens)} pharmacy token(s)")
                
                for token in pharmacy_tokens:
                    status_color = "🟢" if token['status'] == 'Pending' else "🔴" if token['status'] == 'Cancelled' else "🟡"
                    
                    with st.expander(f"{status_color} {token['token_number']} - {token['hospital']}"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write(f"**Patient:** {token['patient_name']}")
                            st.write(f"**Token Number:** {token['token_number']}")
                            st.write(f"**Hospital:** {token['hospital']}")
                            st.write(f"**Location:** {token['location']}")
                            st.write(f"**Urgency:** {token['urgency_level']}")
                        
                        with col2:
                            st.write(f"**Queue Position:** #{token['queue_position']}")
                            st.write(f"**Estimated Time:** {token['estimated_time']} min")
                            st.write(f"**Status:** {token['status']}")
                            st.write(f"**Cost:** FREE")
                            st.write(f"**Method:** {token['prescription_method']}")
                        
                        # Prescription details
                        st.markdown("**Prescription Details:**")
                        st.text_area("", value=token['prescription_details'], height=80, disabled=True, key=f"prescription_{token['token_id']}")
                        
                        if token['special_instructions']:
                            st.write(f"**Special Instructions:** {token['special_instructions']}")
                        
                        # Cancel button
                        if token['status'] == 'Pending':
                            if st.button(f"Cancel Token {token['token_number']}", key=f"cancel_token_{token['token_id']}"):
                                cancel_result = st.session_state.booking_manager.cancel_pharmacy_token(token['token_id'])
                                if cancel_result['success']:
                                    st.success("Pharmacy token cancelled successfully")
                                    st.rerun()
                                else:
                                    st.error(f"Cancellation failed: {cancel_result['error']}")
            else:
                st.info("No pharmacy tokens found for this email address")
        
        with tab3:
            # Get patient lab test bookings
            lab_tests = st.session_state.booking_manager.get_patient_lab_tests(patient_email)
            
            if lab_tests:
                st.success(f"Found {len(lab_tests)} lab test booking(s)")
                
                for lab_test in lab_tests:
                    status_color = "🟢" if lab_test['status'] == 'Confirmed' else "🔴"
                    
                    with st.expander(f"{status_color} {lab_test['booking_id']} - {lab_test['test_category']}"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write(f"**Patient:** {lab_test['patient_name']}")
                            st.write(f"**Hospital:** {lab_test['hospital']}")
                            st.write(f"**Location:** {lab_test['location']}")
                            st.write(f"**Test Category:** {lab_test['test_category']}")
                            st.write(f"**Urgency:** {lab_test['urgency_level']}")
                        
                        with col2:
                            st.write(f"**Test Date:** {lab_test['test_date']}")
                            st.write(f"**Time Slot:** {lab_test['time_slot']}")
                            st.write(f"**Queue Number:** #{lab_test['queue_number']}")
                            st.write(f"**Status:** {lab_test['status']}")
                            st.write(f"**Cost:** FREE")
                        
                        # Selected tests
                        st.markdown("**Selected Tests:**")
                        for test in lab_test['selected_tests']:
                            st.write(f"✅ {test}")
                        
                        if lab_test['requires_fasting']:
                            st.warning("⚠️ **Fasting Required:** 8-12 hours before test")
                        
                        if lab_test['special_instructions']:
                            st.write(f"**Special Instructions:** {lab_test['special_instructions']}")
                        
                        st.write(f"**Prescribing Doctor:** {lab_test['prescribing_doctor']}")
                        
                        # Cancel button
                        if lab_test['status'] == 'Confirmed':
                            if st.button(f"Cancel Lab Test {lab_test['booking_id']}", key=f"cancel_lab_{lab_test['booking_id']}"):
                                cancel_result = st.session_state.booking_manager.cancel_lab_test(lab_test['booking_id'])
                                if cancel_result['success']:
                                    st.success("Lab test booking cancelled successfully")
                                    st.rerun()
                                else:
                                    st.error(f"Cancellation failed: {cancel_result['error']}")
            else:
                st.info("No lab test bookings found for this email address")
    else:
        st.info("Please enter your email address to view your bookings and tokens")

# PAGE: ANALYTICS DASHBOARD
elif service_type == "📊 Analytics Dashboard":
    st.markdown("### 📊 Government Hospital Analytics Dashboard")
    st.markdown('<div class="free-service">📈 Real-time Analytics for Healthcare Management</div>', unsafe_allow_html=True)
    
    # Create tabs for different analytics
    tab1, tab2 = st.tabs(["📈 Booking Trends Analysis", "🗺️ Geographic Distribution"])
    
    with tab1:
        st.markdown("#### 📈 Booking Trends & Patterns Analysis")
        
        # Get booking trends data
        trends_data = analyze_booking_trends(st.session_state.booking_manager)
        
        # Debug information
        st.write(f"Debug: trends_data type: {type(trends_data)}")
        if trends_data:
            st.write(f"Debug: trends_data keys: {trends_data.keys() if isinstance(trends_data, dict) else 'Not a dict'}")
            if isinstance(trends_data, dict) and 'total_bookings' in trends_data:
                st.write(f"Debug: total_bookings: {trends_data['total_bookings']}")
        
        if trends_data and isinstance(trends_data, dict) and trends_data.get('total_bookings', 0) > 0:
            # Overview metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Bookings", trends_data['total_bookings'])
            
            with col2:
                clinic_bookings = trends_data['service_distribution'].get('Clinic Booking', 0)
                st.metric("Clinic Appointments", clinic_bookings)
            
            with col3:
                pharmacy_tokens = trends_data['service_distribution'].get('Pharmacy Token', 0)
                st.metric("Pharmacy Tokens", pharmacy_tokens)
            
            with col4:
                lab_tests = trends_data['service_distribution'].get('Lab Test', 0)
                st.metric("Lab Tests", lab_tests)
            
            # Service Distribution Pie Chart
            st.markdown("#### 🎯 Service Type Distribution")
            fig, ax = plt.subplots(figsize=(10, 6))
            
            services = list(trends_data['service_distribution'].keys())
            counts = list(trends_data['service_distribution'].values())
            colors = ['#1f4e79', '#27ae60', '#e74c3c']
            
            ax.pie(counts, labels=services, autopct='%1.1f%%', colors=colors[:len(services)], startangle=90)
            ax.set_title('Distribution of Government Hospital Services', fontsize=14, fontweight='bold')
            st.pyplot(fig)
            
            # Peak Hours Analysis
            st.markdown("#### ⏰ Peak Hours Analysis")
            if not trends_data['hourly_patterns'].empty:
                fig, ax = plt.subplots(figsize=(12, 6))
                
                # Pivot data for better visualization
                hourly_pivot = trends_data['hourly_patterns'].pivot(index='booking_hour', columns='service_type', values='count').fillna(0)
                
                hourly_pivot.plot(kind='bar', ax=ax, color=['#1f4e79', '#27ae60', '#e74c3c'])
                ax.set_title('Booking Patterns by Hour of Day', fontsize=14, fontweight='bold')
                ax.set_xlabel('Hour of Day')
                ax.set_ylabel('Number of Bookings')
                ax.legend(title='Service Type')
                ax.grid(True, alpha=0.3)
                plt.xticks(rotation=0)
                st.pyplot(fig)
                
                # Peak hours insights
                total_hourly = trends_data['hourly_patterns'].groupby('booking_hour')['count'].sum()
                peak_hour = total_hourly.idxmax()
                peak_count = total_hourly.max()
                
                st.info(f"🔥 **Peak Hour:** {peak_hour}:00 with {peak_count} total bookings")
            
            # Weekly Patterns
            st.markdown("#### 📅 Weekly Booking Patterns")
            if not trends_data['weekly_patterns'].empty:
                fig, ax = plt.subplots(figsize=(12, 6))
                
                # Define day order
                day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
                weekly_pivot = trends_data['weekly_patterns'].pivot(index='booking_day_name', columns='service_type', values='count').fillna(0)
                weekly_pivot = weekly_pivot.reindex(day_order, fill_value=0)
                
                weekly_pivot.plot(kind='bar', ax=ax, color=['#1f4e79', '#27ae60', '#e74c3c'])
                ax.set_title('Booking Patterns by Day of Week', fontsize=14, fontweight='bold')
                ax.set_xlabel('Day of Week')
                ax.set_ylabel('Number of Bookings')
                ax.legend(title='Service Type')
                ax.grid(True, alpha=0.3)
                plt.xticks(rotation=45)
                st.pyplot(fig)
                
                # Weekly insights
                total_weekly = trends_data['weekly_patterns'].groupby('booking_day_name')['count'].sum()
                busiest_day = total_weekly.idxmax()
                busiest_count = total_weekly.max()
                
                st.info(f"📈 **Busiest Day:** {busiest_day} with {busiest_count} total bookings")
            
            # Daily Trends (Recent)
            st.markdown("#### 📊 Recent Daily Trends")
            if not trends_data['daily_trends'].empty:
                # Show last 30 days
                recent_daily = trends_data['daily_trends'].copy()
                recent_daily['booking_date'] = pd.to_datetime(recent_daily['booking_date'])
                cutoff_date = datetime.now() - timedelta(days=30)
                recent_daily = recent_daily[recent_daily['booking_date'] >= cutoff_date]
                
                if not recent_daily.empty:
                    fig, ax = plt.subplots(figsize=(14, 6))
                    
                    for service in recent_daily['service_type'].unique():
                        service_data = recent_daily[recent_daily['service_type'] == service]
                        ax.plot(service_data['booking_date'], service_data['count'], 
                               marker='o', label=service, linewidth=2)
                    
                    ax.set_title('Daily Booking Trends (Last 30 Days)', fontsize=14, fontweight='bold')
                    ax.set_xlabel('Date')
                    ax.set_ylabel('Number of Bookings')
                    ax.legend(title='Service Type')
                    ax.grid(True, alpha=0.3)
                    plt.xticks(rotation=45)
                    st.pyplot(fig)
                
                # Calculate average daily bookings
                avg_daily = trends_data['daily_trends'].groupby('service_type')['count'].mean()
                st.markdown("#### 📈 Average Daily Bookings by Service")
                for service, avg in avg_daily.items():
                    st.metric(f"{service}", f"{avg:.1f} per day")
        
        else:
            st.info("📊 No booking data available yet. Start making bookings to see trends analysis!")
            
            # Show sample insights
            st.markdown("#### 🔍 What You'll See Here:")
            st.markdown("""
            - **Peak Hours:** Identify busiest times of day for different services
            - **Weekly Patterns:** Understand which days are most popular
            - **Service Distribution:** See the breakdown of clinic vs pharmacy vs lab bookings
            - **Trends Over Time:** Track booking patterns daily and monthly
            - **Capacity Planning:** Data to help optimize resource allocation
            """)
    
    with tab2:
        st.markdown("#### 🗺️ Geographic Patient Distribution Analysis")
        
        # Get geographic data
        geo_data = analyze_geographic_distribution(st.session_state.booking_manager)
        
        if geo_data and not geo_data['location_totals'].empty:
            # Location overview
            st.markdown("#### 🏥 Hospital Utilization by Location")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Location-wise booking distribution
                fig, ax = plt.subplots(figsize=(10, 8))
                
                locations = geo_data['location_totals']['location']
                booking_counts = geo_data['location_totals']['total_bookings']
                
                bars = ax.bar(locations, booking_counts, color='#1f4e79', alpha=0.7)
                ax.set_title('Total Bookings by Location', fontsize=14, fontweight='bold')
                ax.set_xlabel('Location')
                ax.set_ylabel('Number of Bookings')
                ax.grid(True, alpha=0.3)
                
                # Add value labels on bars
                for bar in bars:
                    height = bar.get_height()
                    ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                           f'{int(height)}', ha='center', va='bottom')
                
                plt.xticks(rotation=45, ha='right')
                st.pyplot(fig)
            
            with col2:
                # Service type distribution by location
                if not geo_data['location_bookings'].empty:
                    fig, ax = plt.subplots(figsize=(10, 8))
                    
                    # Create a pivot table for stacked bar chart
                    location_service_pivot = geo_data['location_bookings'].pivot(
                        index='location', columns='service_type', values='booking_count'
                    ).fillna(0)
                    
                    location_service_pivot.plot(kind='bar', stacked=True, ax=ax, 
                                              color=['#1f4e79', '#27ae60', '#e74c3c'])
                    ax.set_title('Service Distribution by Location', fontsize=14, fontweight='bold')
                    ax.set_xlabel('Location')
                    ax.set_ylabel('Number of Bookings')
                    ax.legend(title='Service Type', bbox_to_anchor=(1.05, 1), loc='upper left')
                    ax.grid(True, alpha=0.3)
                    plt.xticks(rotation=45, ha='right')
                    st.pyplot(fig)
            
            # Detailed location metrics
            st.markdown("#### 📊 Location Performance Metrics")
            
            # Calculate location statistics
            location_stats = []
            for _, row in geo_data['location_totals'].iterrows():
                location = row['location']
                total_bookings = row['total_bookings']
                
                # Get service breakdown for this location
                location_services = geo_data['location_bookings'][
                    geo_data['location_bookings']['location'] == location
                ]
                
                clinic_count = location_services[
                    location_services['service_type'] == 'Clinic Booking'
                ]['booking_count'].sum() if not location_services.empty else 0
                
                pharmacy_count = location_services[
                    location_services['service_type'] == 'Pharmacy Token'
                ]['booking_count'].sum() if not location_services.empty else 0
                
                lab_count = location_services[
                    location_services['service_type'] == 'Lab Test'
                ]['booking_count'].sum() if not location_services.empty else 0
                
                location_stats.append({
                    'Location': location,
                    'Total Bookings': total_bookings,
                    'Clinic Appointments': clinic_count,
                    'Pharmacy Tokens': pharmacy_count,
                    'Lab Tests': lab_count,
                    'Utilization %': f"{(total_bookings / geo_data['location_totals']['total_bookings'].sum() * 100):.1f}%"
                })
            
            stats_df = pd.DataFrame(location_stats)
            st.dataframe(stats_df, use_container_width=True)
            
            # Hospital utilization details
            if not geo_data['hospital_utilization'].empty:
                st.markdown("#### 🏥 Individual Hospital Performance")
                
                # Create hospital utilization chart
                fig, ax = plt.subplots(figsize=(14, 8))
                
                hospital_util = geo_data['hospital_utilization'].copy()
                hospital_util['hospital_short'] = hospital_util['hospital'].str.replace(
                    'Teaching Hospital |District General Hospital |Provincial General Hospital |Base Hospital ', 
                    '', regex=True
                )
                
                # Group by location and create grouped bar chart
                locations = hospital_util['location'].unique()
                colors = plt.cm.Set3(np.linspace(0, 1, len(locations)))
                
                x_pos = 0
                x_labels = []
                x_positions = []
                location_labels_added = set()  # Track which location labels we've added
                
                for i, location in enumerate(locations):
                    location_hospitals = hospital_util[hospital_util['location'] == location]
                    
                    for _, hospital in location_hospitals.iterrows():
                        # Only add label for the first hospital of each location
                        label = location if location not in location_labels_added else ""
                        if location not in location_labels_added:
                            location_labels_added.add(location)
                        
                        ax.bar(x_pos, hospital['utilization_count'], 
                              color=colors[i], alpha=0.7, label=label)
                        x_labels.append(hospital['hospital_short'])
                        x_positions.append(x_pos)
                        x_pos += 1
                    
                    x_pos += 0.5  # Add space between locations
                
                ax.set_title('Hospital Utilization Across All Locations', fontsize=14, fontweight='bold')
                ax.set_xlabel('Hospital')
                ax.set_ylabel('Number of Bookings')
                ax.set_xticks(x_positions)
                ax.set_xticklabels(x_labels, rotation=45, ha='right')
                ax.grid(True, alpha=0.3)
                ax.legend(title='Location')
                
                st.pyplot(fig)
            
            # Geographic insights
            st.markdown("#### 🎯 Geographic Insights")
            
            top_location = geo_data['location_totals'].iloc[0]
            total_all_bookings = geo_data['location_totals']['total_bookings'].sum()
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    "Most Popular Location", 
                    top_location['location'],
                    f"{top_location['total_bookings']} bookings"
                )
            
            with col2:
                avg_per_location = geo_data['location_totals']['total_bookings'].mean()
                st.metric(
                    "Average per Location", 
                    f"{avg_per_location:.1f}",
                    "bookings"
                )
            
            with col3:
                location_coverage = len(geo_data['location_totals'])
                st.metric(
                    "Locations Served", 
                    location_coverage,
                    f"out of {len(GovernmentHospitalDataGenerator.LOCATIONS)}"
                )
            
            # Distribution efficiency
            st.markdown("#### 📈 Distribution Efficiency Analysis")
            
            efficiency_data = []
            for _, row in geo_data['location_totals'].iterrows():
                location = row['location']
                bookings = row['total_bookings']
                
                # Get number of hospitals in this location
                hospitals_in_location = len(st.session_state.hospital_data['hospitals'][
                    st.session_state.hospital_data['hospitals']['location'] == location
                ])
                
                efficiency = bookings / hospitals_in_location if hospitals_in_location > 0 else 0
                
                efficiency_data.append({
                    'Location': location,
                    'Hospitals': hospitals_in_location,
                    'Total Bookings': bookings,
                    'Bookings per Hospital': f"{efficiency:.1f}",
                    'Efficiency Score': f"{(efficiency / avg_per_location * 100):.0f}%" if avg_per_location > 0 else "0%"
                })
            
            efficiency_df = pd.DataFrame(efficiency_data)
            st.dataframe(efficiency_df, use_container_width=True)
            
            st.info("💡 **Efficiency Score** shows how well each location utilizes its hospital resources compared to the average.")
        
        else:
            st.info("🗺️ No geographic data available yet. Start making bookings to see distribution analysis!")
            
            # Show sample insights
            st.markdown("#### 🔍 What You'll See Here:")
            st.markdown("""
            - **Location Performance:** Compare booking volumes across different cities
            - **Hospital Utilization:** See which hospitals are most/least utilized
            - **Service Distribution:** Understand service preferences by location
            - **Efficiency Metrics:** Identify underutilized resources
            - **Geographic Coverage:** Track service reach across Sri Lanka
            """)

# PAGE: EMERGENCY SERVICES
elif service_type == "🚨 Emergency Services":
    st.markdown("### 🚨 Emergency Medical Services")
    
    # Emergency banner
    st.error("🚨 **FOR LIFE-THREATENING EMERGENCIES, CALL 1990 IMMEDIATELY** 🚨")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🏥 Emergency Hospitals by Location")
        
        for location in GovernmentHospitalDataGenerator.LOCATIONS:
            hospitals = st.session_state.hospital_data['hospitals'][
                st.session_state.hospital_data['hospitals']['location'] == location
            ]
            
            with st.expander(f"🏥 {location} Emergency Services"):
                for _, hospital in hospitals.iterrows():
                    st.markdown(f"**{hospital['name']}**")
                    st.write(f"📞 Emergency: {hospital['emergency_hotline']}")
                    st.write(f"📱 Contact: {hospital['contact']}")
                    st.write("🚑 24/7 Ambulance Service Available")
                    st.write("🆓 All emergency services are FREE")
                    st.markdown("---")
    
    with col2:
        st.markdown("#### 📞 Emergency Contact Numbers")
        
        emergency_contacts = {
            "🚑 National Emergency": "1990",
            "🚑 Ambulance Service": "110", 
            "🚔 Police Emergency": "119",
            "🔥 Fire & Rescue": "011-2422222",
            "🏥 National Hospital": "011-2691111",
            "☎️ Tourist Helpline": "1912"
        }
        
        for service, number in emergency_contacts.items():
            st.error(f"**{service}:** {number}")
        
        st.markdown("#### 🆘 What to do in Emergency")
        st.markdown("""
        1. **Call 1990** for immediate medical emergency
        2. **Stay calm** and provide clear information
        3. **Give location** details clearly
        4. **Follow instructions** from emergency operator
        5. **Visit nearest** government hospital emergency department
        6. **Bring patient ID** if available
        """)
        
        st.info("💡 **Remember:** All emergency medical treatment in government hospitals is completely FREE for all citizens and visitors to Sri Lanka.")

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("---")
st.markdown("### 🇱🇰 Government Hospital System - Sri Lanka")
st.markdown("**Free Healthcare for All** | **Ministry of Health** | **National Healthcare Network**")
st.markdown("*Consolidated Application - Programming for AI Course*")