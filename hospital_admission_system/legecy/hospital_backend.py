"""
Hospital Admission Assistant - Complete Backend System
A comprehensive hospital information and booking system with OOP, data analysis, and file handling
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
# DATA GENERATION MODULE
# ============================================================================

class HospitalDataGenerator:
    """Generates synthetic hospital and medical service data"""
    
    DEPARTMENTS = ['Cardiology', 'Neurology', 'Orthopedics', 'Pediatrics', 
                   'General Medicine', 'Surgery', 'Dermatology', 'Psychiatry',
                   'Gynecology', 'ENT', 'Ophthalmology', 'Emergency Medicine']
    
    DOCTORS = {
        'Cardiology': ['Dr. Samantha Perera', 'Dr. Rajesh Kumar', 'Dr. Nimal Silva'],
        'Neurology': ['Dr. Priya Fernandez', 'Dr. Arjun Mendis', 'Dr. Sarah de Silva'],
        'Orthopedics': ['Dr. Chaminda Rathnayake', 'Dr. Lakshmi Jayawardena'],
        'Pediatrics': ['Dr. Malini Wijesinghe', 'Dr. Rohan Gunawardena'],
        'General Medicine': ['Dr. Sunitha Bandara', 'Dr. Kamal Dissanayake'],
        'Surgery': ['Dr. Tharaka Amarasinghe', 'Dr. Indira Wickramasinghe'],
        'Dermatology': ['Dr. Chathuri Gunasekara', 'Dr. Nuwan Perera'],
        'Psychiatry': ['Dr. Mahesh Fernando', 'Dr. Anoma Rajapakse'],
        'Gynecology': ['Dr. Dilani Seneviratne', 'Dr. Ruwani Cooray'],
        'ENT': ['Dr. Asanka Jayasinghe', 'Dr. Thilini Ratnayake'],
        'Ophthalmology': ['Dr. Chamara Liyanage', 'Dr. Nadeesha Silva'],
        'Emergency Medicine': ['Dr. Dinesh Kumara', 'Dr. Shanika Mendis']
    }
    
    LAB_TESTS = [
        'Complete Blood Count (CBC)', 'Blood Sugar (Fasting)', 'Blood Sugar (Random)',
        'Lipid Profile', 'Liver Function Tests', 'Kidney Function Tests',
        'Thyroid Function Tests (TSH, T3, T4)', 'Urine Full Report',
        'ECG (Electrocardiogram)', 'Chest X-Ray', 'Ultrasound Scan',
        'HbA1c (Diabetes)', 'Vitamin D Level', 'Vitamin B12 Level',
        'ESR (Erythrocyte Sedimentation Rate)', 'CRP (C-Reactive Protein)',
        'Blood Pressure Monitoring', 'Bone Density Scan', 'Mammography',
        'Pap Smear', 'Prostate Specific Antigen (PSA)', 'Stool Analysis'
    ]
    
    HEALTH_PACKAGES = [
        'Basic Health Screening',
        'Executive Wellness Package',
        'Senior Citizen Package',
        'Women\'s Health Package',
        'Men\'s Health Package',
        'Cardiac Health Package',
        'Diabetes Management Package',
        'Annual Physical Checkup'
    ]
    
    @classmethod
    def generate_doctors(cls):
        """Generate doctor data with specialties and availability"""
        data = []
        for dept in cls.DEPARTMENTS:
            doctors = cls.DOCTORS.get(dept, [])
            for doctor in doctors:
                # Generate time slots
                morning_slots = ['9:00 AM', '10:00 AM', '11:00 AM']
                evening_slots = ['3:00 PM', '4:00 PM', '5:00 PM']
                available_slots = morning_slots + evening_slots
                
                data.append({
                    'id': f"D{len(data)+1:03d}",
                    'name': doctor,
                    'department': dept,
                    'qualification': f"MBBS, MD ({dept})",
                    'experience_years': random.randint(5, 25),
                    'rating': round(random.uniform(4.0, 5.0), 1),
                    'consultation_fee': random.randint(2000, 8000),
                    'available_days': 'Monday to Friday',
                    'available_slots': ', '.join(random.sample(available_slots, random.randint(3, 5))),
                    'reviews_count': random.randint(50, 500),
                    'contact': f"+94-{random.randint(70, 77)}-{random.randint(1000000, 9999999)}",
                    'is_available': random.choice([True, True, True, False])  # 75% available
                })
        return pd.DataFrame(data)
    
    @classmethod
    def generate_lab_tests(cls):
        """Generate lab test data with pricing and requirements"""
        data = []
        for test in cls.LAB_TESTS:
            # Determine test requirements
            if 'Fasting' in test or 'Sugar' in test:
                requirements = 'Fasting required (8-12 hours)'
            elif 'Urine' in test:
                requirements = 'First morning urine sample preferred'
            elif 'X-Ray' in test or 'Scan' in test:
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
                'price': random.randint(500, 5000),
                'requirements': requirements,
                'sample_type': cls._get_sample_type(test),
                'report_time': report_time,
                'rating': round(random.uniform(4.2, 4.9), 1),
                'reviews_count': random.randint(100, 1000),
                'available': True
            })
        return pd.DataFrame(data)
    
    @classmethod
    def _get_test_category(cls, test_name):
        """Categorize lab tests"""
        if any(word in test_name.lower() for word in ['blood', 'cbc', 'sugar', 'lipid']):
            return 'Blood Tests'
        elif any(word in test_name.lower() for word in ['urine', 'stool']):
            return 'Sample Analysis'
        elif any(word in test_name.lower() for word in ['x-ray', 'scan', 'ecg', 'mammography']):
            return 'Imaging & Diagnostics'
        elif any(word in test_name.lower() for word in ['thyroid', 'vitamin', 'hormone']):
            return 'Hormonal Tests'
        else:
            return 'General Tests'
    
    @classmethod
    def _get_sample_type(cls, test_name):
        """Determine sample type needed"""
        if any(word in test_name.lower() for word in ['blood', 'cbc', 'sugar', 'lipid', 'thyroid']):
            return 'Blood'
        elif 'urine' in test_name.lower():
            return 'Urine'
        elif 'stool' in test_name.lower():
            return 'Stool'
        elif any(word in test_name.lower() for word in ['x-ray', 'scan', 'ecg', 'mammography']):
            return 'Imaging'
        else:
            return 'Blood'
    
    @classmethod
    def generate_health_packages(cls):
        """Generate health checkup packages"""
        data = []
        for package in cls.HEALTH_PACKAGES:
            # Generate tests included based on package type
            if 'Basic' in package:
                included_tests = random.sample(cls.LAB_TESTS[:10], random.randint(5, 8))
                price_range = (8000, 12000)
            elif 'Executive' in package:
                included_tests = random.sample(cls.LAB_TESTS, random.randint(12, 16))
                price_range = (15000, 25000)
            elif 'Senior' in package:
                senior_tests = ['Blood Sugar (Fasting)', 'Blood Pressure Monitoring', 'Bone Density Scan', 'ECG']
                included_tests = senior_tests + random.sample(cls.LAB_TESTS, random.randint(8, 10))
                price_range = (12000, 18000)
            elif 'Women' in package:
                women_tests = ['Mammography', 'Pap Smear', 'Bone Density Scan']
                included_tests = women_tests + random.sample(cls.LAB_TESTS, random.randint(8, 12))
                price_range = (10000, 16000)
            elif 'Men' in package:
                men_tests = ['Prostate Specific Antigen (PSA)', 'ECG']
                included_tests = men_tests + random.sample(cls.LAB_TESTS, random.randint(8, 12))
                price_range = (10000, 16000)
            elif 'Cardiac' in package:
                cardiac_tests = ['ECG', 'Lipid Profile', 'Blood Pressure Monitoring']
                included_tests = cardiac_tests + random.sample(cls.LAB_TESTS, random.randint(6, 8))
                price_range = (8000, 14000)
            elif 'Diabetes' in package:
                diabetes_tests = ['Blood Sugar (Fasting)', 'HbA1c (Diabetes)', 'Kidney Function Tests']
                included_tests = diabetes_tests + random.sample(cls.LAB_TESTS, random.randint(6, 8))
                price_range = (6000, 10000)
            else:  # Annual Physical
                included_tests = random.sample(cls.LAB_TESTS, random.randint(10, 14))
                price_range = (12000, 20000)
            
            data.append({
                'id': f"P{len(data)+1:03d}",
                'name': package,
                'description': cls._get_package_description(package),
                'price': random.randint(price_range[0], price_range[1]),
                'tests_included': ', '.join(included_tests[:10]),  # Limit display
                'total_tests': len(included_tests),
                'duration': '2-3 hours',
                'rating': round(random.uniform(4.3, 4.9), 1),
                'reviews_count': random.randint(50, 300),
                'available': True,
                'age_group': cls._get_age_group(package)
            })
        return pd.DataFrame(data)
    
    @classmethod
    def _get_package_description(cls, package_name):
        """Get description for health packages"""
        descriptions = {
            'Basic Health Screening': 'Essential health tests for general wellness monitoring',
            'Executive Wellness Package': 'Comprehensive health assessment for busy professionals',
            'Senior Citizen Package': 'Specialized health screening for adults 60+ years',
            'Women\'s Health Package': 'Complete health checkup focusing on women\'s specific needs',
            'Men\'s Health Package': 'Tailored health screening for men\'s wellness',
            'Cardiac Health Package': 'Heart health focused screening and assessment',
            'Diabetes Management Package': 'Comprehensive diabetes monitoring and control tests',
            'Annual Physical Checkup': 'Complete yearly health assessment for all ages'
        }
        return descriptions.get(package_name, 'Comprehensive health screening package')
    
    @classmethod
    def _get_age_group(cls, package_name):
        """Get recommended age group for packages"""
        if 'Senior' in package_name:
            return '60+ years'
        elif 'Executive' in package_name:
            return '25-60 years'
        elif 'Basic' in package_name:
            return '18+ years'
        else:
            return 'All ages'
    
    @classmethod
    def generate_patient_reviews(cls):
        """Generate patient reviews and testimonials"""
        review_templates = [
            "Excellent service and professional staff. The doctor was very thorough and explained everything clearly.",
            "Great experience! The facilities are modern and clean. Highly recommend this hospital.",
            "Very satisfied with the care received. The medical team is knowledgeable and caring.",
            "Outstanding service quality. The booking process was smooth and the staff was helpful.",
            "Professional and efficient service. The lab results were accurate and timely.",
            "Impressed with the cleanliness and organization of the hospital.",
            "The doctor took time to listen to my concerns and provided excellent treatment.",
            "Smooth appointment process and minimal waiting time. Very pleased.",
            "High-quality medical care with compassionate staff members.",
            "Modern facilities and advanced equipment. Great medical expertise."
        ]
        
        patient_names = [
            "Anil Perera", "Swarna Fernando", "Kasun Silva", "Nethmi Wijesinghe",
            "Ruwan Jayawardena", "Dilani Gunawardena", "Chamara Mendis", "Thilini Rajapakse",
            "Mahesh Bandara", "Sanduni Cooray", "Roshan de Silva", "Kavitha Seneviratne"
        ]
        
        data = []
        for i in range(50):  # Generate 50 reviews
            data.append({
                'id': f"R{i+1:03d}",
                'patient_name': random.choice(patient_names),
                'service_type': random.choice(['OPD', 'Lab Test', 'Health Package']),
                'rating': random.choice([4, 4, 4, 5, 5, 5]),  # Mostly 4-5 ratings
                'review_text': random.choice(review_templates),
                'date': (datetime.now() - timedelta(days=random.randint(1, 365))).strftime('%Y-%m-%d'),
                'verified': True
            })
        return pd.DataFrame(data)

# ============================================================================
# CORE OOP STRUCTURE - BASE CLASSES
# ============================================================================

class MedicalEntity:
    """Base class for all medical entities - demonstrates OOP inheritance"""
    
    def __init__(self, entity_id, name, rating, contact):
        self.entity_id = entity_id
        self.name = name
        self.rating = rating
        self.contact = contact
    
    def get_info(self):
        """Return basic information about the entity"""
        return {
            'ID': self.entity_id,
            'Name': self.name,
            'Rating': self.rating,
            'Contact': self.contact
        }
    
    def get_rating_category(self):
        """Categorize rating into quality levels"""
        if self.rating >= 4.5:
            return "Excellent"
        elif self.rating >= 4.0:
            return "Very Good"
        elif self.rating >= 3.5:
            return "Good"
        else:
            return "Average"
    
    def __str__(self):
        return f"{self.name} (Rating: {self.rating})"

class MedicalService(MedicalEntity):
    """Abstract base class for medical services"""
    
    def __init__(self, entity_id, name, rating, contact, service_type, price):
        super().__init__(entity_id, name, rating, contact)
        self.service_type = service_type
        self.price = price
    
    def get_price_category(self):
        """Categorize service by price"""
        if self.price < 2000:
            return "Affordable"
        elif self.price < 5000:
            return "Moderate"
        else:
            return "Premium"

class Doctor(MedicalService):
    """Doctor class with specific medical attributes"""
    
    def __init__(self, entity_id, name, rating, contact, department, qualification,
                 experience_years, consultation_fee, available_days, available_slots, reviews_count):
        super().__init__(entity_id, name, rating, contact, 'Consultation', consultation_fee)
        self.department = department
        self.qualification = qualification
        self.experience_years = experience_years
        self.available_days = available_days
        self.available_slots = available_slots.split(', ') if isinstance(available_slots, str) else available_slots
        self.reviews_count = reviews_count
        self.is_available = True
    
    def get_experience_level(self):
        """Categorize doctor by experience"""
        if self.experience_years >= 20:
            return "Senior Consultant"
        elif self.experience_years >= 10:
            return "Consultant"
        elif self.experience_years >= 5:
            return "Specialist"
        else:
            return "Junior Doctor"
    
    def is_slot_available(self, time_slot):
        """Check if doctor is available at specific time"""
        return time_slot in self.available_slots and self.is_available
    
    def get_info(self):
        info = super().get_info()
        info.update({
            'Department': self.department,
            'Qualification': self.qualification,
            'Experience': f"{self.experience_years} years",
            'Experience Level': self.get_experience_level(),
            'Consultation Fee': f"LKR {self.price}",
            'Available Days': self.available_days,
            'Available Slots': ', '.join(self.available_slots),
            'Reviews': self.reviews_count,
            'Rating Category': self.get_rating_category()
        })
        return info

class LabTest(MedicalService):
    """Lab test class with specific testing attributes"""
    
    def __init__(self, entity_id, name, rating, price, category, requirements,
                 sample_type, report_time, reviews_count):
        super().__init__(entity_id, name, rating, None, 'Lab Test', price)
        self.category = category
        self.requirements = requirements
        self.sample_type = sample_type
        self.report_time = report_time
        self.reviews_count = reviews_count
        self.available = True
    
    def requires_fasting(self):
        """Check if test requires fasting"""
        return 'fasting' in self.requirements.lower()
    
    def get_urgency_level(self):
        """Determine urgency based on report time"""
        if 'same day' in self.report_time.lower():
            return "Urgent"
        elif 'hours' in self.report_time:
            return "Standard"
        else:
            return "Routine"
    
    def get_info(self):
        info = super().get_info()
        info.update({
            'Category': self.category,
            'Price': f"LKR {self.price}",
            'Requirements': self.requirements,
            'Sample Type': self.sample_type,
            'Report Time': self.report_time,
            'Urgency': self.get_urgency_level(),
            'Reviews': self.reviews_count,
            'Rating Category': self.get_rating_category()
        })
        return info

class HealthPackage(MedicalService):
    """Health package class for comprehensive checkups"""
    
    def __init__(self, entity_id, name, rating, price, description, tests_included,
                 total_tests, duration, reviews_count, age_group):
        super().__init__(entity_id, name, rating, None, 'Health Package', price)
        self.description = description
        self.tests_included = tests_included.split(', ') if isinstance(tests_included, str) else tests_included
        self.total_tests = total_tests
        self.duration = duration
        self.reviews_count = reviews_count
        self.age_group = age_group
        self.available = True
    
    def get_value_rating(self):
        """Calculate value for money rating"""
        cost_per_test = self.price / self.total_tests
        if cost_per_test < 500:
            return "Excellent Value"
        elif cost_per_test < 800:
            return "Good Value"
        else:
            return "Premium"
    
    def is_suitable_for_age(self, age):
        """Check if package is suitable for given age"""
        if self.age_group == "All ages":
            return True
        elif "60+" in self.age_group:
            return age >= 60
        elif "25-60" in self.age_group:
            return 25 <= age <= 60
        elif "18+" in self.age_group:
            return age >= 18
        return True
    
    def get_info(self):
        info = super().get_info()
        info.update({
            'Description': self.description,
            'Price': f"LKR {self.price}",
            'Total Tests': self.total_tests,
            'Duration': self.duration,
            'Age Group': self.age_group,
            'Value Rating': self.get_value_rating(),
            'Reviews': self.reviews_count,
            'Rating Category': self.get_rating_category()
        })
        return info

class PatientReview:
    """Patient review and testimonial class"""
    
    def __init__(self, review_id, patient_name, service_type, rating, review_text, date, verified=True):
        self.review_id = review_id
        self.patient_name = patient_name
        self.service_type = service_type
        self.rating = rating
        self.review_text = review_text
        self.date = datetime.strptime(date, '%Y-%m-%d') if isinstance(date, str) else date
        self.verified = verified
    
    def get_review_age_days(self):
        """Get how many days ago the review was posted"""
        return (datetime.now() - self.date).days
    
    def is_recent_review(self, days=30):
        """Check if review is recent (within specified days)"""
        return self.get_review_age_days() <= days
    
    def get_info(self):
        return {
            'ID': self.review_id,
            'Patient': self.patient_name,
            'Service': self.service_type,
            'Rating': self.rating,
            'Review': self.review_text,
            'Date': self.date.strftime('%Y-%m-%d'),
            'Days Ago': self.get_review_age_days(),
            'Verified': self.verified
        }

# ============================================================================
# BOOKING AND APPOINTMENT CLASSES
# ============================================================================

class Appointment:
    """Base class for all appointments and bookings"""
    
    def __init__(self, patient_name, patient_email, patient_phone, patient_age,
                 service_id, service_name, appointment_date, special_notes=""):
        self.appointment_id = str(uuid4())[:8].upper()
        self.patient_name = patient_name
        self.patient_email = patient_email
        self.patient_phone = patient_phone
        self.patient_age = patient_age
        self.service_id = service_id
        self.service_name = service_name
        self.appointment_date = appointment_date
        self.special_notes = special_notes
        self.booking_timestamp = datetime.now()
        self.status = "Confirmed"
    
    def get_appointment_info(self):
        """Get basic appointment information"""
        return {
            'Appointment ID': self.appointment_id,
            'Patient': self.patient_name,
            'Email': self.patient_email,
            'Phone': self.patient_phone,
            'Age': self.patient_age,
            'Service': self.service_name,
            'Date': self.appointment_date.strftime('%Y-%m-%d'),
            'Status': self.status,
            'Booked On': self.booking_timestamp.strftime('%Y-%m-%d %H:%M')
        }
    
    def cancel_appointment(self):
        """Cancel the appointment"""
        self.status = "Cancelled"
    
    def reschedule_appointment(self, new_date):
        """Reschedule appointment to new date"""
        self.appointment_date = new_date
        self.status = "Rescheduled"
    
    def to_dict(self):
        """Convert appointment to dictionary for storage"""
        return {
            'appointment_id': self.appointment_id,
            'patient_name': self.patient_name,
            'patient_email': self.patient_email,
            'patient_phone': self.patient_phone,
            'patient_age': self.patient_age,
            'service_id': self.service_id,
            'service_name': self.service_name,
            'appointment_date': self.appointment_date.isoformat(),
            'special_notes': self.special_notes,
            'booking_timestamp': self.booking_timestamp.isoformat(),
            'status': self.status,
            'appointment_type': self.__class__.__name__
        }

class DoctorAppointment(Appointment):
    """Doctor consultation appointment"""
    
    def __init__(self, patient_name, patient_email, patient_phone, patient_age,
                 doctor_id, doctor_name, department, appointment_date, time_slot,
                 consultation_fee, special_notes=""):
        super().__init__(patient_name, patient_email, patient_phone, patient_age,
                        doctor_id, doctor_name, appointment_date, special_notes)
        self.department = department
        self.time_slot = time_slot
        self.consultation_fee = consultation_fee
    
    def get_appointment_info(self):
        info = super().get_appointment_info()
        info.update({
            'Department': self.department,
            'Time Slot': self.time_slot,
            'Consultation Fee': f"LKR {self.consultation_fee}",
            'Type': 'Doctor Consultation'
        })
        return info
    
    def to_dict(self):
        data = super().to_dict()
        data.update({
            'department': self.department,
            'time_slot': self.time_slot,
            'consultation_fee': self.consultation_fee
        })
        return data

class LabTestAppointment(Appointment):
    """Lab test appointment"""
    
    def __init__(self, patient_name, patient_email, patient_phone, patient_age,
                 test_id, test_name, category, appointment_date, time_slot,
                 test_price, requirements, special_notes=""):
        super().__init__(patient_name, patient_email, patient_phone, patient_age,
                        test_id, test_name, appointment_date, special_notes)
        self.category = category
        self.time_slot = time_slot
        self.test_price = test_price
        self.requirements = requirements
        self.report_ready_date = self._calculate_report_date()
    
    def _calculate_report_date(self):
        """Calculate when report will be ready"""
        # Simple logic: add 1-2 days for report
        return self.appointment_date + timedelta(days=random.randint(1, 2))
    
    def get_appointment_info(self):
        info = super().get_appointment_info()
        info.update({
            'Category': self.category,
            'Time Slot': self.time_slot,
            'Test Price': f"LKR {self.test_price}",
            'Requirements': self.requirements,
            'Report Ready': self.report_ready_date.strftime('%Y-%m-%d'),
            'Type': 'Lab Test'
        })
        return info
    
    def to_dict(self):
        data = super().to_dict()
        data.update({
            'category': self.category,
            'time_slot': self.time_slot,
            'test_price': self.test_price,
            'requirements': self.requirements,
            'report_ready_date': self.report_ready_date.isoformat()
        })
        return data

class HealthCheckupAppointment(Appointment):
    """Health checkup package appointment"""
    
    def __init__(self, patient_name, patient_email, patient_phone, patient_age,
                 package_id, package_name, appointment_date, time_slot,
                 package_price, total_tests, duration, special_notes=""):
        super().__init__(patient_name, patient_email, patient_phone, patient_age,
                        package_id, package_name, appointment_date, special_notes)
        self.time_slot = time_slot
        self.package_price = package_price
        self.total_tests = total_tests
        self.duration = duration
        self.estimated_completion = self._calculate_completion_time()
    
    def _calculate_completion_time(self):
        """Calculate estimated completion time"""
        # Assuming package starts at 8 AM and takes 2-3 hours
        start_time = datetime.combine(self.appointment_date, time(8, 0))
        duration_hours = int(self.duration.split('-')[0])  # Get first number from "2-3 hours"
        return start_time + timedelta(hours=duration_hours)
    
    def get_appointment_info(self):
        info = super().get_appointment_info()
        info.update({
            'Time Slot': self.time_slot,
            'Package Price': f"LKR {self.package_price}",
            'Total Tests': self.total_tests,
            'Duration': self.duration,
            'Estimated Completion': self.estimated_completion.strftime('%H:%M'),
            'Type': 'Health Checkup'
        })
        return info
    
    def to_dict(self):
        data = super().to_dict()
        data.update({
            'time_slot': self.time_slot,
            'package_price': self.package_price,
            'total_tests': self.total_tests,
            'duration': self.duration,
            'estimated_completion': self.estimated_completion.isoformat()
        })
        return data

# ============================================================================
# FILE HANDLING & APPOINTMENT MANAGEMENT
# ============================================================================

class HospitalAppointmentManager:
    """Manages all hospital appointments with file handling capabilities"""
    
    def __init__(self, data_folder='hospital_data'):
        self.data_folder = data_folder
        self.appointments_file = os.path.join(data_folder, 'appointments.json')
        self.patients_file = os.path.join(data_folder, 'patients.csv')
        self.checkup_bookings_file = os.path.join(data_folder, 'checkup_bookings.txt')
        self.reports_folder = os.path.join(data_folder, 'lab_reports')
        
        # Create data folder and files if they don't exist
        self._initialize_files()
    
    def _initialize_files(self):
        """Initialize hospital data files"""
        # Create main data folder
        if not os.path.exists(self.data_folder):
            os.makedirs(self.data_folder)
        
        # Create reports folder
        if not os.path.exists(self.reports_folder):
            os.makedirs(self.reports_folder)
        
        # Initialize appointments file
        if not os.path.exists(self.appointments_file):
            with open(self.appointments_file, 'w') as f:
                json.dump([], f)
        
        # Initialize patients file
        if not os.path.exists(self.patients_file):
            df = pd.DataFrame(columns=['patient_name', 'patient_email', 'patient_phone', 
                                     'patient_age', 'total_appointments', 'total_spent', 
                                     'last_visit', 'medical_history'])
            df.to_csv(self.patients_file, index=False)
        
        # Initialize checkup bookings file
        if not os.path.exists(self.checkup_bookings_file):
            with open(self.checkup_bookings_file, 'w') as f:
                f.write("Hospital Checkup Bookings\n")
                f.write("=" * 50 + "\n\n")
    
    def make_appointment(self, appointment):
        """Add a new appointment to the system"""
        try:
            # Load existing appointments
            with open(self.appointments_file, 'r') as f:
                appointments = json.load(f)
            
            # Add new appointment
            appointments.append(appointment.to_dict())
            
            # Save back to file
            with open(self.appointments_file, 'w') as f:
                json.dump(appointments, f, indent=2, default=str)
            
            # Update patient data
            self._update_patient_data(appointment)
            
            # For health checkup, also save to text file
            if isinstance(appointment, HealthCheckupAppointment):
                self._save_checkup_booking(appointment)
            
            return {
                'success': True,
                'appointment_id': appointment.appointment_id,
                'message': f'Appointment confirmed! Your booking ID is {appointment.appointment_id}'
            }
        
        except Exception as e:
            return {
                'success': False,
                'message': f'Error making appointment: {str(e)}'
            }
    
    def _update_patient_data(self, appointment):
        """Update patient information in CSV file"""
        try:
            # Load existing patients
            patients_df = pd.read_csv(self.patients_file)
            
            # Check if patient exists
            existing_patient = patients_df[patients_df['patient_email'] == appointment.patient_email]
            
            if len(existing_patient) > 0:
                # Update existing patient
                idx = existing_patient.index[0]
                patients_df.loc[idx, 'total_appointments'] += 1
                
                # Add cost based on appointment type
                if hasattr(appointment, 'consultation_fee'):
                    patients_df.loc[idx, 'total_spent'] += appointment.consultation_fee
                elif hasattr(appointment, 'test_price'):
                    patients_df.loc[idx, 'total_spent'] += appointment.test_price
                elif hasattr(appointment, 'package_price'):
                    patients_df.loc[idx, 'total_spent'] += appointment.package_price
                
                patients_df.loc[idx, 'last_visit'] = appointment.appointment_date.strftime('%Y-%m-%d')
            else:
                # Add new patient
                cost = 0
                if hasattr(appointment, 'consultation_fee'):
                    cost = appointment.consultation_fee
                elif hasattr(appointment, 'test_price'):
                    cost = appointment.test_price
                elif hasattr(appointment, 'package_price'):
                    cost = appointment.package_price
                
                new_patient = {
                    'patient_name': appointment.patient_name,
                    'patient_email': appointment.patient_email,
                    'patient_phone': appointment.patient_phone,
                    'patient_age': appointment.patient_age,
                    'total_appointments': 1,
                    'total_spent': cost,
                    'last_visit': appointment.appointment_date.strftime('%Y-%m-%d'),
                    'medical_history': ''
                }
                patients_df = pd.concat([patients_df, pd.DataFrame([new_patient])], ignore_index=True)
            
            # Save updated patient data
            patients_df.to_csv(self.patients_file, index=False)
        
        except Exception as e:
            print(f"Error updating patient data: {e}")
    
    def _save_checkup_booking(self, appointment):
        """Save health checkup booking to text file"""
        try:
            with open(self.checkup_bookings_file, 'a') as f:
                f.write(f"Booking ID: {appointment.appointment_id}\n")
                f.write(f"Patient: {appointment.patient_name}\n")
                f.write(f"Package: {appointment.service_name}\n")
                f.write(f"Date: {appointment.appointment_date.strftime('%Y-%m-%d')}\n")
                f.write(f"Time: {appointment.time_slot}\n")
                f.write(f"Price: LKR {appointment.package_price}\n")
                f.write(f"Confirmation ID: {appointment.appointment_id}\n")
                f.write(f"Booked on: {appointment.booking_timestamp.strftime('%Y-%m-%d %H:%M')}\n")
                if appointment.special_notes:
                    f.write(f"Special Notes: {appointment.special_notes}\n")
                f.write("-" * 50 + "\n\n")
        except Exception as e:
            print(f"Error saving checkup booking: {e}")
    
    def get_all_appointments(self):
        """Get all appointments from file"""
        try:
            with open(self.appointments_file, 'r') as f:
                appointments_data = json.load(f)
            return appointments_data
        except Exception as e:
            print(f"Error loading appointments: {e}")
            return []
    
    def get_appointments_by_patient(self, patient_email):
        """Get all appointments for a specific patient"""
        all_appointments = self.get_all_appointments()
        patient_appointments = [a for a in all_appointments if a['patient_email'] == patient_email]
        return patient_appointments
    
    def get_appointment_by_id(self, appointment_id):
        """Get a specific appointment by ID"""
        all_appointments = self.get_all_appointments()
        for appointment in all_appointments:
            if appointment['appointment_id'] == appointment_id:
                return appointment
        return None
    
    def cancel_appointment(self, appointment_id):
        """Cancel an appointment"""
        try:
            # Load appointments
            with open(self.appointments_file, 'r') as f:
                appointments = json.load(f)
            
            # Find and cancel appointment
            for appointment in appointments:
                if appointment['appointment_id'] == appointment_id:
                    appointment['status'] = 'Cancelled'
                    break
            else:
                return {'success': False, 'message': 'Appointment not found'}
            
            # Save updated appointments
            with open(self.appointments_file, 'w') as f:
                json.dump(appointments, f, indent=2, default=str)
            
            return {'success': True, 'message': 'Appointment cancelled successfully'}
        
        except Exception as e:
            return {'success': False, 'message': f'Error cancelling appointment: {str(e)}'}
    
    def generate_lab_report(self, appointment_id, test_results):
        """Generate and save lab report"""
        try:
            appointment = self.get_appointment_by_id(appointment_id)
            if not appointment or appointment['appointment_type'] != 'LabTestAppointment':
                return {'success': False, 'message': 'Lab test appointment not found'}
            
            # Create report content
            report_content = f"""
HOSPITAL LAB REPORT
==================
Report ID: {appointment_id}
Patient Name: {appointment['patient_name']}
Test: {appointment['service_name']}
Date: {appointment['appointment_date']}
Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}

TEST RESULTS:
{test_results}

This is a computer-generated report.
For any queries, please contact the laboratory.
            """
            
            # Save report
            report_filename = f"lab_report_{appointment_id}.txt"
            report_path = os.path.join(self.reports_folder, report_filename)
            
            with open(report_path, 'w') as f:
                f.write(report_content)
            
            return {
                'success': True,
                'report_path': report_path,
                'message': 'Lab report generated successfully'
            }
        
        except Exception as e:
            return {'success': False, 'message': f'Error generating report: {str(e)}'}
    
    def get_patient_data(self):
        """Get patient data as DataFrame"""
        try:
            return pd.read_csv(self.patients_file)
        except Exception as e:
            print(f"Error loading patient data: {e}")
            return pd.DataFrame()
    
    def get_checkup_bookings(self):
        """Read checkup bookings from text file"""
        try:
            with open(self.checkup_bookings_file, 'r') as f:
                content = f.read()
            return content
        except Exception as e:
            return f"Error reading checkup bookings: {str(e)}"
    
    def export_appointments_to_csv(self, filename='all_appointments.csv'):
        """Export all appointments to CSV format"""
        try:
            appointments_data = self.get_all_appointments()
            if appointments_data:
                df = pd.DataFrame(appointments_data)
                export_path = os.path.join(self.data_folder, filename)
                df.to_csv(export_path, index=False)
                return {'success': True, 'path': export_path}
            else:
                return {'success': False, 'message': 'No appointments to export'}
        except Exception as e:
            return {'success': False, 'message': f'Error exporting: {str(e)}'}

# ============================================================================
# HOSPITAL DATA ANALYZER
# ============================================================================

class HospitalDataAnalyzer:
    """Performs statistical analysis on hospital data"""
    
    def __init__(self, data_dict):
        self.data = data_dict
    
    def calculate_department_statistics(self):
        """Calculate statistics by department"""
        df = self.data['doctors']
        
        dept_stats = df.groupby('department').agg({
            'rating': ['mean', 'count'],
            'consultation_fee': ['mean', 'min', 'max'],
            'experience_years': ['mean']
        }).round(2)
        
        dept_stats.columns = ['Avg_Rating', 'Doctor_Count', 'Avg_Fee', 'Min_Fee', 'Max_Fee', 'Avg_Experience']
        return dept_stats.reset_index()
    
    def calculate_price_statistics(self, service_type):
        """Calculate price statistics for different services"""
        if service_type == 'doctors':
            df = self.data['doctors']
            price_col = 'consultation_fee'
        elif service_type == 'lab_tests':
            df = self.data['lab_tests']
            price_col = 'price'
        elif service_type == 'health_packages':
            df = self.data['health_packages']
            price_col = 'price'
        else:
            return None
        
        stats = {
            'mean': df[price_col].mean(),
            'median': df[price_col].median(),
            'min': df[price_col].min(),
            'max': df[price_col].max(),
            'std': df[price_col].std(),
            'total_options': len(df)
        }
        return stats
    
    def get_top_rated_services(self, service_type, top_n=5):
        """Get top-rated services"""
        df = self.data[service_type]
        return df.nlargest(top_n, 'rating')
    
    def analyze_appointment_patterns(self, appointment_manager):
        """Analyze appointment booking patterns"""
        appointments = appointment_manager.get_all_appointments()
        if not appointments:
            return {'message': 'No appointment data available'}
        
        df = pd.DataFrame(appointments)
        df['appointment_date'] = pd.to_datetime(df['appointment_date'])
        df['booking_timestamp'] = pd.to_datetime(df['booking_timestamp'])
        
        analysis = {
            'total_appointments': len(df),
            'appointments_by_type': df['appointment_type'].value_counts().to_dict(),
            'appointments_by_status': df['status'].value_counts().to_dict(),
            'busiest_month': df['appointment_date'].dt.month.mode().iloc[0] if len(df) > 0 else None,
            'average_age': df['patient_age'].mean() if 'patient_age' in df.columns else None
        }
        
        return analysis

# ============================================================================
# MAIN HOSPITAL SYSTEM CLASS
# ============================================================================

class HospitalAdmissionAssistant:
    """Main hospital system class integrating all components"""
    
    def __init__(self):
        print("🏥 Initializing Hospital Admission Assistant...")
        print("📊 Generating medical data...")
        
        # Generate data
        self.data = {
            'doctors': HospitalDataGenerator.generate_doctors(),
            'lab_tests': HospitalDataGenerator.generate_lab_tests(),
            'health_packages': HospitalDataGenerator.generate_health_packages(),
            'reviews': HospitalDataGenerator.generate_patient_reviews()
        }
        
        # Initialize components
        self.analyzer = HospitalDataAnalyzer(self.data)
        self.appointment_manager = HospitalAppointmentManager()
        
        print(f"✅ Hospital system initialized successfully!")
        print(f"🏥 Departments: {', '.join(HospitalDataGenerator.DEPARTMENTS)}")
        print(f"👨‍⚕️ Doctors: {len(self.data['doctors'])}")
        print(f"🧪 Lab Tests: {len(self.data['lab_tests'])}")
        print(f"📋 Health Packages: {len(self.data['health_packages'])}")
        print(f"⭐ Patient Reviews: {len(self.data['reviews'])}")
        print("\n" + "="*80 + "\n")
    
    def get_doctors_by_department(self, department):
        """Get all doctors in a specific department"""
        return self.data['doctors'][self.data['doctors']['department'] == department]
    
    def search_doctors(self, department=None, max_fee=None, min_rating=None):
        """Search doctors by criteria"""
        df = self.data['doctors'].copy()
        
        if department:
            df = df[df['department'] == department]
        if max_fee:
            df = df[df['consultation_fee'] <= max_fee]
        if min_rating:
            df = df[df['rating'] >= min_rating]
        
        return df
    
    def search_lab_tests(self, category=None, max_price=None, search_term=None):
        """Search lab tests by criteria"""
        df = self.data['lab_tests'].copy()
        
        if category:
            df = df[df['category'] == category]
        if max_price:
            df = df[df['price'] <= max_price]
        if search_term:
            df = df[df['name'].str.contains(search_term, case=False, na=False)]
        
        return df
    
    def search_health_packages(self, max_price=None, age_group=None):
        """Search health packages by criteria"""
        df = self.data['health_packages'].copy()
        
        if max_price:
            df = df[df['price'] <= max_price]
        if age_group:
            df = df[df['age_group'].str.contains(age_group, case=False, na=False)]
        
        return df
    
    def book_doctor_appointment(self, patient_name, patient_email, patient_phone, patient_age,
                               doctor_id, appointment_date, time_slot, special_notes=""):
        """Book a doctor appointment"""
        # Find doctor details
        doctor = self.data['doctors'][self.data['doctors']['id'] == doctor_id]
        if len(doctor) == 0:
            return {'success': False, 'message': 'Doctor not found'}
        
        doctor_info = doctor.iloc[0]
        
        # Create appointment
        appointment = DoctorAppointment(
            patient_name=patient_name,
            patient_email=patient_email,
            patient_phone=patient_phone,
            patient_age=patient_age,
            doctor_id=doctor_id,
            doctor_name=doctor_info['name'],
            department=doctor_info['department'],
            appointment_date=appointment_date,
            time_slot=time_slot,
            consultation_fee=doctor_info['consultation_fee'],
            special_notes=special_notes
        )
        
        return self.appointment_manager.make_appointment(appointment)
    
    def book_lab_test(self, patient_name, patient_email, patient_phone, patient_age,
                      test_id, appointment_date, time_slot, special_notes=""):
        """Book a lab test"""
        # Find test details
        test = self.data['lab_tests'][self.data['lab_tests']['id'] == test_id]
        if len(test) == 0:
            return {'success': False, 'message': 'Lab test not found'}
        
        test_info = test.iloc[0]
        
        # Create appointment
        appointment = LabTestAppointment(
            patient_name=patient_name,
            patient_email=patient_email,
            patient_phone=patient_phone,
            patient_age=patient_age,
            test_id=test_id,
            test_name=test_info['name'],
            category=test_info['category'],
            appointment_date=appointment_date,
            time_slot=time_slot,
            test_price=test_info['price'],
            requirements=test_info['requirements'],
            special_notes=special_notes
        )
        
        return self.appointment_manager.make_appointment(appointment)
    
    def book_health_checkup(self, patient_name, patient_email, patient_phone, patient_age,
                           package_id, appointment_date, time_slot, special_notes=""):
        """Book a health checkup package"""
        # Find package details
        package = self.data['health_packages'][self.data['health_packages']['id'] == package_id]
        if len(package) == 0:
            return {'success': False, 'message': 'Health package not found'}
        
        package_info = package.iloc[0]
        
        # Create appointment
        appointment = HealthCheckupAppointment(
            patient_name=patient_name,
            patient_email=patient_email,
            patient_phone=patient_phone,
            patient_age=patient_age,
            package_id=package_id,
            package_name=package_info['name'],
            appointment_date=appointment_date,
            time_slot=time_slot,
            package_price=package_info['price'],
            total_tests=package_info['total_tests'],
            duration=package_info['duration'],
            special_notes=special_notes
        )
        
        return self.appointment_manager.make_appointment(appointment)
    
    def get_patient_appointments(self, patient_email):
        """Get all appointments for a patient"""
        return self.appointment_manager.get_appointments_by_patient(patient_email)
    
    def cancel_appointment(self, appointment_id):
        """Cancel an appointment"""
        return self.appointment_manager.cancel_appointment(appointment_id)
    
    def get_patient_reviews(self, service_type=None):
        """Get patient reviews, optionally filtered by service type"""
        df = self.data['reviews'].copy()
        if service_type:
            df = df[df['service_type'] == service_type]
        return df
    
    def export_all_data(self, folder_path='hospital_exports'):
        """Export all hospital data to CSV files"""
        try:
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)
            
            # Export each dataset
            self.data['doctors'].to_csv(f'{folder_path}/doctors.csv', index=False)
            self.data['lab_tests'].to_csv(f'{folder_path}/lab_tests.csv', index=False)
            self.data['health_packages'].to_csv(f'{folder_path}/health_packages.csv', index=False)
            self.data['reviews'].to_csv(f'{folder_path}/patient_reviews.csv', index=False)
            
            print(f"✅ Hospital data exported successfully to '{folder_path}/' folder!")
            return True
        except Exception as e:
            print(f"❌ Error exporting data: {e}")
            return False

# ============================================================================
# DEMO FUNCTION
# ============================================================================

def run_hospital_demo():
    """Run comprehensive demo of the hospital system"""
    
    # Initialize system
    system = HospitalAdmissionAssistant()
    
    # Display sample data
    print("📊 SAMPLE DOCTOR DATA:")
    print(system.data['doctors'].head())
    
    print("\n🧪 SAMPLE LAB TESTS:")
    print(system.data['lab_tests'].head())
    
    print("\n📋 SAMPLE HEALTH PACKAGES:")
    print(system.data['health_packages'].head())
    
    # Demo searches
    print("\n🔍 SEARCHING CARDIOLOGY DOCTORS:")
    cardiology_docs = system.get_doctors_by_department('Cardiology')
    print(cardiology_docs[['name', 'rating', 'consultation_fee', 'available_slots']])
    
    print("\n🧪 SEARCHING BLOOD TESTS:")
    blood_tests = system.search_lab_tests(category='Blood Tests')
    print(blood_tests[['name', 'price', 'requirements', 'report_time']])
    
    # Demo booking (using sample data)
    print("\n📅 DEMO BOOKING:")
    if len(cardiology_docs) > 0:
        doctor_id = cardiology_docs.iloc[0]['id']
        booking_result = system.book_doctor_appointment(
            patient_name="John Doe",
            patient_email="john.doe@email.com",
            patient_phone="+94-77-1234567",
            patient_age=35,
            doctor_id=doctor_id,
            appointment_date=datetime.now() + timedelta(days=3),
            time_slot="10:00 AM",
            special_notes="First consultation"
        )
        print(f"Booking result: {booking_result}")
    
    # Demo statistics
    print("\n📊 DEPARTMENT STATISTICS:")
    dept_stats = system.analyzer.calculate_department_statistics()
    print(dept_stats)
    
    print("\n✅ Hospital demo completed!")

if __name__ == "__main__":
    run_hospital_demo()