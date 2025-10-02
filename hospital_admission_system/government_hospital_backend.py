"""
Government Hospital System - Complete Backend for Sri Lankan Public Healthcare
A comprehensive government hospital clinic booking system with location-based services and free healthcare
"""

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
warnings.filterwarnings('ignore')

# Set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# ============================================================================
# GOVERNMENT HOSPITAL DATA GENERATION MODULE
# ============================================================================

class GovernmentHospitalDataGenerator:
    """Generates synthetic government hospital and clinic data for Sri Lankan public healthcare system"""
    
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
    
    # Clinic Session Structure (Government Hospital Standard)
    CLINIC_SESSIONS = {
        'Morning': {'start': '08:00 AM', 'end': '12:00 PM', 'max_patients': 20},
        'Afternoon': {'start': '01:00 PM', 'end': '05:00 PM', 'max_patients': 20}
    }
    
    # Government Hospital Services (Free of Charge)
    GOVERNMENT_SERVICES = [
        'Free Medical Consultations',
        'Free Diagnostic Tests', 
        'Free Emergency Care',
        'Free Surgical Procedures',
        'Free Essential Medications'
    ]
    
    # Sri Lankan Medical Professionals with SLMC Registration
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
    
    # Free Laboratory Tests in Government Hospitals
    LAB_TESTS = [
        'Complete Blood Count (CBC)',
        'Blood Sugar (Fasting)',
        'Blood Sugar (Random)',
        'Urine Full Report',
        'ECG (Electrocardiogram)',
        'Chest X-Ray',
        'Blood Pressure Monitoring',
        'ESR (Erythrocyte Sedimentation Rate)',
        'Stool Analysis',
        'Basic Blood Chemistry'
    ]
    
    @classmethod
    def generate_government_hospitals(cls):
        """Generate government hospital data with location and category information"""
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
                        'services': ', '.join(cls.GOVERNMENT_SERVICES),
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
        """Generate doctor data with location assignments and clinic information"""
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
                    
                    # SLMC Registration Number
                    slmc_reg = f"SLMC/{random.randint(1000, 9999)}/{random.randint(2015, 2024)}"
                    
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
                        'slmc_registration': slmc_reg,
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
    
    @classmethod
    def generate_lab_tests(cls):
        """Generate free lab test data for government hospitals"""
        data = []
        for test in cls.LAB_TESTS:
            # Determine test requirements
            if 'Fasting' in test or 'Sugar' in test:
                requirements = 'Fasting required (8-12 hours)'
            elif 'Urine' in test:
                requirements = 'First morning urine sample preferred'
            elif 'X-Ray' in test or 'ECG' in test:
                requirements = 'No special preparation needed'
            else:
                requirements = 'No fasting required'
            
            # Determine report time
            if 'X-Ray' in test or 'ECG' in test:
                report_time = 'Same day'
            elif 'CBC' in test or 'Sugar' in test:
                report_time = '2-4 hours'
            else:
                report_time = '24-48 hours'
            
            data.append({
                'id': f"T{len(data)+1:03d}",
                'name': test,
                'category': cls._get_test_category(test),
                'cost': 'Free',  # Government hospitals provide free tests
                'requirements': requirements,
                'sample_type': cls._get_sample_type(test),
                'report_time': report_time,
                'available': True,
                'government_service': True
            })
        return pd.DataFrame(data)
    
    @classmethod
    def _get_test_category(cls, test_name):
        """Categorize lab tests"""
        if any(word in test_name.lower() for word in ['blood', 'cbc', 'sugar', 'chemistry']):
            return 'Blood Tests'
        elif any(word in test_name.lower() for word in ['urine', 'stool']):
            return 'Sample Analysis'
        elif any(word in test_name.lower() for word in ['x-ray', 'ecg']):
            return 'Basic Diagnostics'
        else:
            return 'General Tests'
    
    @classmethod
    def _get_sample_type(cls, test_name):
        """Determine sample type needed"""
        if any(word in test_name.lower() for word in ['blood', 'cbc', 'sugar', 'chemistry']):
            return 'Blood'
        elif 'urine' in test_name.lower():
            return 'Urine'
        elif 'stool' in test_name.lower():
            return 'Stool'
        elif any(word in test_name.lower() for word in ['x-ray', 'ecg']):
            return 'Imaging'
        else:
            return 'Blood'

# ============================================================================
# CLINIC BOOKING SYSTEM CLASSES
# ============================================================================

class ClinicBooking:
    """Base class for clinic bookings in government hospitals"""
    
    def __init__(self, patient_name, patient_email, patient_phone, patient_age,
                 doctor_id, doctor_name, clinic, department, location, hospital,
                 appointment_date, session, queue_number, special_notes=""):
        self.booking_id = str(uuid4())[:8].upper()
        self.patient_name = patient_name
        self.patient_email = patient_email
        self.patient_phone = patient_phone
        self.patient_age = patient_age
        self.doctor_id = doctor_id
        self.doctor_name = doctor_name
        self.clinic = clinic
        self.department = department
        self.location = location
        self.hospital = hospital
        self.appointment_date = appointment_date
        self.session = session  # Morning or Afternoon
        self.queue_number = queue_number
        self.special_notes = special_notes
        self.booking_time = datetime.now()
        self.status = 'Confirmed'
    
    def get_booking_info(self):
        """Get formatted booking information"""
        return {
            'Booking ID': self.booking_id,
            'Patient Name': self.patient_name,
            'Doctor': self.doctor_name,
            'Clinic': self.clinic,
            'Hospital': self.hospital,
            'Location': self.location,
            'Date': self.appointment_date.strftime('%Y-%m-%d'),
            'Session': self.session,
            'Queue Number': self.queue_number,
            'Status': self.status,
            'Cost': 'Free (Government Hospital)'
        }
    
    def to_dict(self):
        """Convert booking to dictionary for JSON storage"""
        return {
            'booking_id': self.booking_id,
            'patient_name': self.patient_name,
            'patient_email': self.patient_email,
            'patient_phone': self.patient_phone,
            'patient_age': self.patient_age,
            'doctor_id': self.doctor_id,
            'doctor_name': self.doctor_name,
            'clinic': self.clinic,
            'department': self.department,
            'location': self.location,
            'hospital': self.hospital,
            'appointment_date': self.appointment_date.isoformat(),
            'session': self.session,
            'queue_number': self.queue_number,
            'special_notes': self.special_notes,
            'booking_time': self.booking_time.isoformat(),
            'status': self.status,
            'type': 'Clinic Booking'
        }

class LabTestBooking(ClinicBooking):
    """Lab test booking for government hospitals"""
    
    def __init__(self, patient_name, patient_email, patient_phone, patient_age,
                 test_id, test_name, location, hospital, appointment_date, 
                 session, queue_number, special_notes=""):
        super().__init__(patient_name, patient_email, patient_phone, patient_age,
                        test_id, f"Lab Test: {test_name}", "Laboratory", "Laboratory",
                        location, hospital, appointment_date, session, queue_number, special_notes)
        self.test_name = test_name
    
    def get_booking_info(self):
        info = super().get_booking_info()
        info.update({
            'Test Name': self.test_name,
            'Type': 'Laboratory Test'
        })
        return info

class PharmacyToken:
    """Pharmacy token for medicine collection in government hospitals"""
    
    def __init__(self, patient_name, patient_email, patient_phone, patient_age,
                 hospital, location, prescription_details, prescription_method,
                 prescribing_doctor="", urgency_level="Normal", special_instructions=""):
        self.token_id = str(uuid4())[:8].upper()
        self.token_number = f"PH{random.randint(1000, 9999)}"
        self.patient_name = patient_name
        self.patient_email = patient_email
        self.patient_phone = patient_phone
        self.patient_age = patient_age
        self.hospital = hospital
        self.location = location
        self.prescription_details = prescription_details
        self.prescription_method = prescription_method
        self.prescribing_doctor = prescribing_doctor
        self.urgency_level = urgency_level
        self.special_instructions = special_instructions
        self.queue_position = self._generate_queue_position()
        self.estimated_time = self._calculate_estimated_time()
        self.status = 'Pending'
        self.created_time = datetime.now()
        self.cost = 'FREE'
    
    def _generate_queue_position(self):
        """Generate queue position based on urgency"""
        if self.urgency_level == "Emergency":
            return random.randint(1, 3)
        elif self.urgency_level == "Urgent":
            return random.randint(1, 8)
        else:
            return random.randint(1, 20)
    
    def _calculate_estimated_time(self):
        """Calculate estimated waiting time based on queue position and urgency"""
        base_time = self.queue_position * 3  # 3 minutes per person ahead
        
        if self.urgency_level == "Emergency":
            return min(base_time, 10)
        elif self.urgency_level == "Urgent":
            return min(base_time, 25)
        else:
            return base_time
    
    def get_token_info(self):
        """Get formatted token information"""
        return {
            'Token ID': self.token_id,
            'Token Number': self.token_number,
            'Patient Name': self.patient_name,
            'Hospital': self.hospital,
            'Location': self.location,
            'Queue Position': f"#{self.queue_position}",
            'Estimated Time': f"{self.estimated_time} minutes",
            'Urgency Level': self.urgency_level,
            'Status': self.status,
            'Cost': self.cost
        }
    
    def to_dict(self):
        """Convert token to dictionary for JSON storage"""
        return {
            'token_id': self.token_id,
            'token_number': self.token_number,
            'patient_name': self.patient_name,
            'patient_email': self.patient_email,
            'patient_phone': self.patient_phone,
            'patient_age': self.patient_age,
            'hospital': self.hospital,
            'location': self.location,
            'prescription_details': self.prescription_details,
            'prescription_method': self.prescription_method,
            'prescribing_doctor': self.prescribing_doctor,
            'urgency_level': self.urgency_level,
            'special_instructions': self.special_instructions,
            'queue_position': self.queue_position,
            'estimated_time': self.estimated_time,
            'status': self.status,
            'created_time': self.created_time.isoformat(),
            'cost': self.cost,
            'type': 'Pharmacy Token'
        }

# ============================================================================
# GOVERNMENT HOSPITAL BOOKING MANAGER
# ============================================================================

class GovernmentHospitalBookingManager:
    """Manages all government hospital clinic bookings with file handling capabilities"""
    
    def __init__(self, data_folder='hospital_data'):
        self.data_folder = data_folder
        self.bookings_file = os.path.join(data_folder, 'clinic_bookings.json')
        self.patients_file = os.path.join(data_folder, 'patients.csv')
        self.queue_file = os.path.join(data_folder, 'clinic_queue.txt')
        self.pharmacy_tokens_file = os.path.join(data_folder, 'pharmacy_tokens.json')
        
        # Initialize files
        self._initialize_files()
    
    def _initialize_files(self):
        """Initialize government hospital data files"""
        # Create main data folder
        if not os.path.exists(self.data_folder):
            os.makedirs(self.data_folder)
        
        # Initialize bookings file
        if not os.path.exists(self.bookings_file):
            with open(self.bookings_file, 'w') as f:
                json.dump([], f)
        
        # Initialize patients file
        if not os.path.exists(self.patients_file):
            df = pd.DataFrame(columns=['patient_name', 'patient_email', 'patient_phone', 
                                     'patient_age', 'total_bookings', 'last_visit', 'location_preference'])
            df.to_csv(self.patients_file, index=False)
        
        # Initialize queue file
        if not os.path.exists(self.queue_file):
            with open(self.queue_file, 'w') as f:
                f.write("Government Hospital Clinic Queue System\\n")
                f.write("=" * 50 + "\\n")
        
        # Initialize pharmacy tokens file
        if not os.path.exists(self.pharmacy_tokens_file):
            with open(self.pharmacy_tokens_file, 'w') as f:
                json.dump([], f)
    
    def book_clinic_appointment(self, booking_data):
        """Book a clinic appointment in government hospital"""
        try:
            # Calculate queue number for the session
            queue_number = self._get_next_queue_number(
                booking_data['doctor_id'], 
                booking_data['appointment_date'], 
                booking_data['session']
            )
            
            # Create booking
            booking = ClinicBooking(
                patient_name=booking_data['patient_name'],
                patient_email=booking_data['patient_email'],
                patient_phone=booking_data['patient_phone'],
                patient_age=booking_data['patient_age'],
                doctor_id=booking_data['doctor_id'],
                doctor_name=booking_data['doctor_name'],
                clinic=booking_data['clinic'],
                department=booking_data['department'],
                location=booking_data['location'],
                hospital=booking_data['hospital'],
                appointment_date=booking_data['appointment_date'],
                session=booking_data['session'],
                queue_number=queue_number,
                special_notes=booking_data.get('special_notes', '')
            )
            
            # Save booking
            self._save_booking(booking)
            
            # Update patient records
            self._update_patient_record(booking)
            
            # Add to queue file
            self._add_to_queue(booking)
            
            return {
                'success': True,
                'booking_id': booking.booking_id,
                'queue_number': queue_number,
                'message': f'Clinic appointment booked successfully. Queue number: {queue_number}'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def _get_next_queue_number(self, doctor_id, appointment_date, session):
        """Get the next available queue number for a specific doctor session"""
        try:
            with open(self.bookings_file, 'r') as f:
                bookings = json.load(f)
            
            # Count existing bookings for this doctor, date, and session
            existing_count = sum(1 for b in bookings 
                               if b.get('doctor_id') == doctor_id 
                               and b.get('appointment_date', '').startswith(appointment_date.strftime('%Y-%m-%d'))
                               and b.get('session') == session)
            
            return existing_count + 1
            
        except Exception:
            return 1
    
    def _save_booking(self, booking):
        """Save booking to JSON file"""
        try:
            with open(self.bookings_file, 'r') as f:
                bookings = json.load(f)
            
            bookings.append(booking.to_dict())
            
            with open(self.bookings_file, 'w') as f:
                json.dump(bookings, f, indent=2, default=str)
                
        except Exception as e:
            print(f"Error saving booking: {e}")
    
    def _update_patient_record(self, booking):
        """Update patient record in CSV file"""
        try:
            df = pd.read_csv(self.patients_file)
            
            # Check if patient exists
            patient_exists = df['patient_email'] == booking.patient_email
            
            if patient_exists.any():
                # Update existing patient
                df.loc[patient_exists, 'total_bookings'] += 1
                df.loc[patient_exists, 'last_visit'] = booking.appointment_date.strftime('%Y-%m-%d')
                df.loc[patient_exists, 'location_preference'] = booking.location
            else:
                # Add new patient
                new_patient = {
                    'patient_name': booking.patient_name,
                    'patient_email': booking.patient_email,
                    'patient_phone': booking.patient_phone,
                    'patient_age': booking.patient_age,
                    'total_bookings': 1,
                    'last_visit': booking.appointment_date.strftime('%Y-%m-%d'),
                    'location_preference': booking.location
                }
                df = pd.concat([df, pd.DataFrame([new_patient])], ignore_index=True)
            
            df.to_csv(self.patients_file, index=False)
            
        except Exception as e:
            print(f"Error updating patient record: {e}")
    
    def _add_to_queue(self, booking):
        """Add booking to queue text file"""
        try:
            with open(self.queue_file, 'a') as f:
                f.write(f"\\n{booking.booking_time.strftime('%Y-%m-%d %H:%M')} - ")
                f.write(f"Patient: {booking.patient_name} | ")
                f.write(f"Doctor: {booking.doctor_name} | ")
                f.write(f"Clinic: {booking.clinic} | ")
                f.write(f"Location: {booking.location} | ")
                f.write(f"Date: {booking.appointment_date.strftime('%Y-%m-%d')} | ")
                f.write(f"Session: {booking.session} | ")
                f.write(f"Queue: #{booking.queue_number}\\n")
                
        except Exception as e:
            print(f"Error adding to queue: {e}")
    
    def get_patient_bookings(self, patient_email):
        """Get all bookings for a patient"""
        try:
            with open(self.bookings_file, 'r') as f:
                bookings = json.load(f)
            
            patient_bookings = [b for b in bookings if b.get('patient_email') == patient_email]
            return patient_bookings
            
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
    
    def generate_pharmacy_token(self, token_data):
        """Generate a pharmacy token for medicine collection"""
        try:
            # Create pharmacy token
            token = PharmacyToken(
                patient_name=token_data['patient_name'],
                patient_email=token_data['patient_email'],
                patient_phone=token_data['patient_phone'],
                patient_age=token_data['patient_age'],
                hospital=token_data['hospital'],
                location=token_data['location'],
                prescription_details=token_data['prescription_details'],
                prescription_method=token_data['prescription_method'],
                prescribing_doctor=token_data.get('prescribing_doctor', ''),
                urgency_level=token_data.get('urgency_level', 'Normal'),
                special_instructions=token_data.get('special_instructions', '')
            )
            
            # Save token
            self._save_pharmacy_token(token)
            
            # Update patient records
            self._update_patient_record_pharmacy(token)
            
            return {
                'success': True,
                'token_id': token.token_id,
                'token_number': token.token_number,
                'queue_position': token.queue_position,
                'estimated_time': token.estimated_time,
                'message': f'Pharmacy token generated successfully. Token number: {token.token_number}'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def _save_pharmacy_token(self, token):
        """Save pharmacy token to JSON file"""
        try:
            with open(self.pharmacy_tokens_file, 'r') as f:
                tokens = json.load(f)
            
            tokens.append(token.to_dict())
            
            with open(self.pharmacy_tokens_file, 'w') as f:
                json.dump(tokens, f, indent=2, default=str)
                
        except Exception as e:
            print(f"Error saving pharmacy token: {e}")
    
    def _update_patient_record_pharmacy(self, token):
        """Update patient record for pharmacy token"""
        try:
            df = pd.read_csv(self.patients_file)
            
            # Check if patient exists
            patient_exists = df['patient_email'] == token.patient_email
            
            if patient_exists.any():
                # Update existing patient
                df.loc[patient_exists, 'total_bookings'] += 1
                df.loc[patient_exists, 'last_visit'] = datetime.now().strftime('%Y-%m-%d')
                df.loc[patient_exists, 'location_preference'] = token.location
            else:
                # Add new patient
                new_patient = {
                    'patient_name': token.patient_name,
                    'patient_email': token.patient_email,
                    'patient_phone': token.patient_phone,
                    'patient_age': token.patient_age,
                    'total_bookings': 1,
                    'last_visit': datetime.now().strftime('%Y-%m-%d'),
                    'location_preference': token.location
                }
                df = pd.concat([df, pd.DataFrame([new_patient])], ignore_index=True)
            
            df.to_csv(self.patients_file, index=False)
            
        except Exception as e:
            print(f"Error updating patient record for pharmacy: {e}")
    
    def get_patient_pharmacy_tokens(self, patient_email):
        """Get all pharmacy tokens for a patient"""
        try:
            with open(self.pharmacy_tokens_file, 'r') as f:
                tokens = json.load(f)
            
            patient_tokens = [t for t in tokens if t.get('patient_email') == patient_email]
            return patient_tokens
            
        except Exception:
            return []
    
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

# ============================================================================
# MAIN GOVERNMENT HOSPITAL SYSTEM CLASS
# ============================================================================

class GovernmentHospitalSystem:
    """Main government hospital system class integrating all components"""
    
    def __init__(self):
        print("🏥 Initializing Government Hospital System...")
        print("📊 Generating government hospital data...")
        
        # Generate data
        self.data = {
            'hospitals': GovernmentHospitalDataGenerator.generate_government_hospitals(),
            'doctors': GovernmentHospitalDataGenerator.generate_doctors_with_location(),
            'lab_tests': GovernmentHospitalDataGenerator.generate_lab_tests()
        }
        
        # Initialize components
        self.booking_manager = GovernmentHospitalBookingManager()
        
        print(f"✅ Government Hospital System initialized successfully!")
        print(f"🏥 Locations: {', '.join(GovernmentHospitalDataGenerator.LOCATIONS)}")
        print(f"🏥 Hospitals: {len(self.data['hospitals'])}")
        print(f"👨‍⚕️ Doctors: {len(self.data['doctors'])}")
        print(f"🧪 Free Lab Tests: {len(self.data['lab_tests'])}")
        print(f"🏛️ Clinics: {', '.join(GovernmentHospitalDataGenerator.DEPARTMENTS)}")
        print("💰 All services are FREE in government hospitals!")
        print("\\n" + "="*80 + "\\n")
    
    def get_hospitals_by_location(self, location):
        """Get all government hospitals in a specific location"""
        return self.data['hospitals'][self.data['hospitals']['location'] == location]
    
    def get_doctors_by_location_and_clinic(self, location, department=None):
        """Get doctors by location and optionally filter by clinic/department"""
        doctors = self.data['doctors'][self.data['doctors']['location'] == location]
        if department:
            doctors = doctors[doctors['department'] == department]
        return doctors
    
    def get_available_sessions(self, doctor_id, appointment_date):
        """Get available sessions for a doctor on a specific date"""
        doctor = self.data['doctors'][self.data['doctors']['id'] == doctor_id]
        if doctor.empty:
            return []
        
        doctor_info = doctor.iloc[0]
        available_sessions = []
        
        if doctor_info['morning_session']:
            available_sessions.append('Morning')
        if doctor_info['afternoon_session']:
            available_sessions.append('Afternoon')
        
        return available_sessions
    
    def book_clinic_appointment(self, patient_name, patient_email, patient_phone, patient_age,
                               doctor_id, appointment_date, session, special_notes=""):
        """Book a clinic appointment"""
        # Get doctor information
        doctor = self.data['doctors'][self.data['doctors']['id'] == doctor_id]
        if doctor.empty:
            return {'success': False, 'error': 'Doctor not found'}
        
        doctor_info = doctor.iloc[0]
        
        # Check if doctor is available for the selected session
        available_sessions = self.get_available_sessions(doctor_id, appointment_date)
        if session not in available_sessions:
            return {'success': False, 'error': f'Doctor not available for {session} session'}
        
        booking_data = {
            'patient_name': patient_name,
            'patient_email': patient_email,
            'patient_phone': patient_phone,
            'patient_age': patient_age,
            'doctor_id': doctor_id,
            'doctor_name': doctor_info['name'],
            'clinic': doctor_info['clinic'],
            'department': doctor_info['department'],
            'location': doctor_info['location'],
            'hospital': doctor_info['hospital'],
            'appointment_date': appointment_date,
            'session': session,
            'special_notes': special_notes
        }
        
        return self.booking_manager.book_clinic_appointment(booking_data)
    
    def search_doctors(self, location=None, department=None, hospital=None):
        """Search doctors by location, department, or hospital"""
        doctors = self.data['doctors'].copy()
        
        if location:
            doctors = doctors[doctors['location'] == location]
        if department:
            doctors = doctors[doctors['department'] == department]
        if hospital:
            doctors = doctors[doctors['hospital'] == hospital]
        
        return doctors
    
    def get_clinic_statistics(self):
        """Get statistics about clinic bookings and usage"""
        try:
            # Location statistics
            location_stats = self.data['doctors'].groupby('location').size().reset_index(name='doctor_count')
            
            # Department statistics
            dept_stats = self.data['doctors'].groupby('department').size().reset_index(name='doctor_count')
            
            # Hospital statistics
            hospital_stats = self.data['hospitals'].groupby(['location', 'category']).size().reset_index(name='hospital_count')
            
            return {
                'locations': location_stats,
                'departments': dept_stats,
                'hospitals': hospital_stats,
                'total_doctors': len(self.data['doctors']),
                'total_hospitals': len(self.data['hospitals']),
                'total_locations': len(GovernmentHospitalDataGenerator.LOCATIONS)
            }
            
        except Exception as e:
            print(f"Error calculating statistics: {e}")
            return {}
    
    def generate_pharmacy_token(self, patient_name, patient_email, patient_phone, patient_age,
                               hospital, location, prescription_details, prescription_method,
                               prescribing_doctor="", urgency_level="Normal", special_instructions=""):
        """Generate a pharmacy token for medicine collection"""
        token_data = {
            'patient_name': patient_name,
            'patient_email': patient_email,
            'patient_phone': patient_phone,
            'patient_age': patient_age,
            'hospital': hospital,
            'location': location,
            'prescription_details': prescription_details,
            'prescription_method': prescription_method,
            'prescribing_doctor': prescribing_doctor,
            'urgency_level': urgency_level,
            'special_instructions': special_instructions
        }
        
        return self.booking_manager.generate_pharmacy_token(token_data)
    
    def get_patient_pharmacy_tokens(self, patient_email):
        """Get all pharmacy tokens for a patient"""
        return self.booking_manager.get_patient_pharmacy_tokens(patient_email)
    
    def cancel_pharmacy_token(self, token_id):
        """Cancel a pharmacy token"""
        return self.booking_manager.cancel_pharmacy_token(token_id)

# ============================================================================
# DEMO FUNCTION
# ============================================================================

def run_government_hospital_demo():
    """Run comprehensive demo of the government hospital system"""
    print("🏥 GOVERNMENT HOSPITAL SYSTEM DEMO")
    print("=" * 60)
    
    # Initialize system
    system = GovernmentHospitalSystem()
    
    # Show locations
    print("📍 AVAILABLE LOCATIONS:")
    for location in GovernmentHospitalDataGenerator.LOCATIONS:
        hospitals = system.get_hospitals_by_location(location)
        print(f"  {location}: {len(hospitals)} government hospitals")
    
    # Show clinics
    print(f"\\n🏥 AVAILABLE CLINICS:")
    for dept, description in GovernmentHospitalDataGenerator.CLINIC_DEPARTMENTS.items():
        print(f"  {dept}: {description}")
    
    # Demo booking
    print("\\n📅 DEMO CLINIC BOOKING:")
    colombo_doctors = system.get_doctors_by_location_and_clinic('Colombo', 'General Medicine')
    if len(colombo_doctors) > 0:
        doctor = colombo_doctors.iloc[0]
        booking_result = system.book_clinic_appointment(
            patient_name="Priya Rajapakse",
            patient_email="priya.rajapakse@email.com",
            patient_phone="+94-77-1234567",
            patient_age=35,
            doctor_id=doctor['id'],
            appointment_date=datetime.now() + timedelta(days=3),
            session="Morning",
            special_notes="First visit to government hospital"
        )
        print(f"Booking result: {booking_result}")
    
    # Show statistics
    print("\\n📊 SYSTEM STATISTICS:")
    stats = system.get_clinic_statistics()
    print(f"Total Government Hospitals: {stats.get('total_hospitals', 0)}")
    print(f"Total Doctors: {stats.get('total_doctors', 0)}")
    print(f"Locations Covered: {stats.get('total_locations', 0)}")
    print("💰 All services are FREE!")
    
    print("\\n✅ Government Hospital System demo completed!")

if __name__ == "__main__":
    run_government_hospital_demo()