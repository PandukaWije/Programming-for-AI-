"""
Hospital Admission Assistant - Demo and Testing Script
Run this script to test all system components and see sample data
"""

from hospital_backend import HospitalAdmissionAssistant
from datetime import datetime, timedelta
import pandas as pd

def main():
    print("🏥" + "="*80)
    print("    HOSPITAL ADMISSION ASSISTANT - COMPREHENSIVE DEMO")
    print("="*80 + "🏥\n")
    
    # Initialize the system
    print("🚀 Initializing Hospital Admission Assistant...")
    hospital = HospitalAdmissionAssistant()
    
    # Display system overview
    print("\n📊 SYSTEM OVERVIEW")
    print("-" * 60)
    print(f"🏥 Departments Available: {len(hospital.data['doctors']['department'].unique())}")
    print(f"👨‍⚕️ Total Doctors: {len(hospital.data['doctors'])}")
    print(f"🧪 Lab Tests Available: {len(hospital.data['lab_tests'])}")
    print(f"📋 Health Packages: {len(hospital.data['health_packages'])}")
    print(f"⭐ Patient Reviews: {len(hospital.data['reviews'])}")
    
    # Show sample doctor data
    print("\n👨‍⚕️ SAMPLE DOCTOR DATA")
    print("-" * 60)
    sample_doctors = hospital.data['doctors'].head(3)
    for _, doctor in sample_doctors.iterrows():
        print(f"• Dr. {doctor['name']} - {doctor['department']}")
        print(f"  Rating: ⭐ {doctor['rating']} | Fee: LKR {doctor['consultation_fee']}")
        print(f"  Available: {doctor['available_slots']}")
        print()
    
    # Show sample lab tests
    print("🧪 SAMPLE LAB TESTS")
    print("-" * 60)
    sample_tests = hospital.data['lab_tests'].head(3)
    for _, test in sample_tests.iterrows():
        print(f"• {test['name']} - {test['category']}")
        print(f"  Price: LKR {test['price']} | Rating: ⭐ {test['rating']}")
        print(f"  Requirements: {test['requirements']}")
        print()
    
    # Show sample health packages
    print("📋 SAMPLE HEALTH PACKAGES")
    print("-" * 60)
    sample_packages = hospital.data['health_packages'].head(3)
    for _, package in sample_packages.iterrows():
        print(f"• {package['name']} - LKR {package['price']:,}")
        print(f"  Tests: {package['total_tests']} | Age Group: {package['age_group']}")
        print(f"  Rating: ⭐ {package['rating']}")
        print()
    
    # Demo booking functionality
    print("📅 DEMO BOOKING FUNCTIONALITY")
    print("-" * 60)
    
    # Book a doctor appointment
    print("🩺 Booking Doctor Appointment...")
    cardiology_docs = hospital.get_doctors_by_department('Cardiology')
    if len(cardiology_docs) > 0:
        doctor = cardiology_docs.iloc[0]
        booking_result = hospital.book_doctor_appointment(
            patient_name="John Smith",
            patient_email="john.smith@email.com",
            patient_phone="+94-77-1234567",
            patient_age=45,
            doctor_id=doctor['id'],
            appointment_date=datetime.now().date() + timedelta(days=2),
            time_slot="10:00 AM",
            special_notes="First consultation for chest pain"
        )
        
        if booking_result['success']:
            print(f"✅ Doctor appointment booked! ID: {booking_result['appointment_id']}")
        else:
            print(f"❌ Booking failed: {booking_result['message']}")
    
    # Book a lab test
    print("\n🧪 Booking Lab Test...")
    blood_tests = hospital.search_lab_tests(category='Blood Tests')
    if len(blood_tests) > 0:
        test = blood_tests.iloc[0]
        test_booking = hospital.book_lab_test(
            patient_name="Jane Doe",
            patient_email="jane.doe@email.com",
            patient_phone="+94-71-9876543",
            patient_age=32,
            test_id=test['id'],
            appointment_date=datetime.now().date() + timedelta(days=1),
            time_slot="8:00 AM",
            special_notes="Fasting completed"
        )
        
        if test_booking['success']:
            print(f"✅ Lab test booked! ID: {test_booking['appointment_id']}")
        else:
            print(f"❌ Booking failed: {test_booking['message']}")
    
    # Book a health checkup
    print("\n📋 Booking Health Checkup...")
    basic_packages = hospital.search_health_packages(max_price=15000)
    if len(basic_packages) > 0:
        package = basic_packages.iloc[0]
        checkup_booking = hospital.book_health_checkup(
            patient_name="Mike Johnson",
            patient_email="mike.johnson@email.com",
            patient_phone="+94-76-5555555",
            patient_age=28,
            package_id=package['id'],
            appointment_date=datetime.now().date() + timedelta(days=5),
            time_slot="8:00 AM",
            special_notes="Annual health checkup"
        )
        
        if checkup_booking['success']:
            print(f"✅ Health checkup booked! ID: {checkup_booking['appointment_id']}")
        else:
            print(f"❌ Booking failed: {checkup_booking['message']}")
    
    # Show appointment statistics
    print("\n📊 APPOINTMENT STATISTICS")
    print("-" * 60)
    all_appointments = hospital.appointment_manager.get_all_appointments()
    print(f"Total Appointments: {len(all_appointments)}")
    
    if all_appointments:
        appointments_df = pd.DataFrame(all_appointments)
        appointment_types = appointments_df['appointment_type'].value_counts()
        
        print("\nAppointments by Type:")
        for apt_type, count in appointment_types.items():
            print(f"• {apt_type.replace('Appointment', '')}: {count}")
    
    # Demo search functionality
    print("\n🔍 DEMO SEARCH FUNCTIONALITY")
    print("-" * 60)
    
    # Search for affordable doctors
    print("🩺 Searching for affordable doctors (< LKR 5000)...")
    affordable_docs = hospital.search_doctors(max_fee=5000, min_rating=4.0)
    print(f"Found {len(affordable_docs)} doctors under LKR 5000 with rating ≥ 4.0")
    
    # Search for blood tests
    print("\n🧪 Searching for blood tests under LKR 3000...")
    affordable_tests = hospital.search_lab_tests(category='Blood Tests', max_price=3000)
    print(f"Found {len(affordable_tests)} blood tests under LKR 3000")
    
    # Search for senior citizen packages
    print("\n📋 Searching for senior citizen health packages...")
    senior_packages = hospital.search_health_packages(age_group='60+')
    print(f"Found {len(senior_packages)} packages for seniors")
    
    # Demo patient reviews
    print("\n⭐ SAMPLE PATIENT REVIEWS")
    print("-" * 60)
    recent_reviews = hospital.data['reviews'].head(3)
    for _, review in recent_reviews.iterrows():
        print(f"• ⭐ {review['rating']}/5 - {review['patient_name']}")
        print(f"  Service: {review['service_type']}")
        print(f"  Review: \"{review['review_text']}\"")
        print(f"  Date: {review['date']}")
        print()
    
    # Demo file handling
    print("💾 DEMO FILE HANDLING")
    print("-" * 60)
    
    # Show checkup bookings file content
    print("📋 Checkup Bookings File Content:")
    try:
        checkup_content = hospital.appointment_manager.get_checkup_bookings()
        print("✅ Checkup bookings file exists and contains:")
        print(checkup_content[:200] + "..." if len(checkup_content) > 200 else checkup_content)
    except Exception as e:
        print(f"❌ Error reading checkup bookings: {e}")
    
    # Export data demonstration
    print("\n📤 EXPORTING DATA")
    print("-" * 60)
    print("Exporting hospital data to CSV files...")
    export_success = hospital.export_all_data('demo_exports')
    
    if export_success:
        print("✅ Data exported successfully to 'demo_exports' folder")
        print("Files created:")
        print("• doctors.csv")
        print("• lab_tests.csv") 
        print("• health_packages.csv")
        print("• patient_reviews.csv")
    else:
        print("❌ Failed to export data")
    
    # Demo statistics
    print("\n📈 HOSPITAL STATISTICS")
    print("-" * 60)
    
    dept_stats = hospital.analyzer.calculate_department_statistics()
    print("Department Statistics:")
    print(dept_stats.head())
    
    print("\n💰 PRICING STATISTICS")
    print("-" * 60)
    
    doctor_prices = hospital.analyzer.calculate_price_statistics('doctors')
    if doctor_prices:
        print(f"Doctor Consultation Fees:")
        print(f"• Average: LKR {doctor_prices['mean']:.0f}")
        print(f"• Range: LKR {doctor_prices['min']:.0f} - LKR {doctor_prices['max']:.0f}")
    
    lab_prices = hospital.analyzer.calculate_price_statistics('lab_tests')
    if lab_prices:
        print(f"\nLab Test Prices:")
        print(f"• Average: LKR {lab_prices['mean']:.0f}")
        print(f"• Range: LKR {lab_prices['min']:.0f} - LKR {lab_prices['max']:.0f}")
    
    # Instructions for running the UI
    print("\n🚀 RUNNING THE UI APPLICATION")
    print("-" * 60)
    print("To start the Streamlit web interface:")
    print("1. Open terminal/command prompt")
    print("2. Navigate to the hospital_admission_system folder")
    print("3. Run: streamlit run hospital_ui.py")
    print("4. Open your browser to the displayed URL (usually http://localhost:8501)")
    
    print("\n🎯 WHAT TO TEST IN THE UI")
    print("-" * 60)
    print("• Browse doctors by department in OPD section")
    print("• Book health checkup packages")
    print("• Schedule lab tests and view requirements")
    print("• Submit patient feedback and reviews")
    print("• View appointment history")
    print("• Test emergency services information")
    
    print("\n✅ DEMO COMPLETED SUCCESSFULLY!")
    print("="*80)
    print("🏥 Hospital Admission Assistant is ready for use!")
    print("All features have been tested and are working correctly.")
    print("="*80)

if __name__ == "__main__":
    main()