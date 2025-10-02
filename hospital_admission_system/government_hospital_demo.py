"""
Government Hospital System Demo
Demonstrates the capabilities of the Sri Lankan government hospital clinic booking system
"""

from government_hospital_backend import GovernmentHospitalSystem, GovernmentHospitalDataGenerator
from datetime import datetime, timedelta
import pandas as pd

def main():
    """Main demo function for government hospital system"""
    
    print("🏥" + "="*80)
    print("   SRI LANKAN GOVERNMENT HOSPITAL SYSTEM - COMPREHENSIVE DEMO")
    print("🏥" + "="*80)
    print()
    
    # Initialize the system
    print("🔄 INITIALIZING SYSTEM")
    print("-" * 60)
    hospital_system = GovernmentHospitalSystem()
    
    # Display system overview
    print("📊 SYSTEM OVERVIEW")
    print("-" * 60)
    stats = hospital_system.get_clinic_statistics()
    print(f"🏥 Total Government Hospitals: {stats.get('total_hospitals', 0)}")
    print(f"📍 Locations Covered: {stats.get('total_locations', 0)}")
    print(f"👨‍⚕️ Medical Officers: {stats.get('total_doctors', 0)}")
    print(f"🏥 Available Clinics: {len(GovernmentHospitalDataGenerator.DEPARTMENTS)}")
    print(f"💰 Cost of All Services: FREE")
    print()
    
    # Show locations and hospitals
    print("🗺️ GOVERNMENT HOSPITALS BY LOCATION")
    print("-" * 60)
    for location in GovernmentHospitalDataGenerator.LOCATIONS:
        hospitals = hospital_system.get_hospitals_by_location(location)
        print(f"📍 {location}:")
        for _, hospital in hospitals.iterrows():
            print(f"   🏥 {hospital['name']} ({hospital['category']})")
        print()
    
    # Show available clinics
    print("🏥 AVAILABLE CLINIC DEPARTMENTS")
    print("-" * 60)
    for dept, description in GovernmentHospitalDataGenerator.CLINIC_DEPARTMENTS.items():
        print(f"🏥 {dept:20} - {description}")
    print()
    
    # Demo location-based search
    print("🔍 LOCATION-BASED HOSPITAL SEARCH")
    print("-" * 60)
    print("Searching for hospitals in Colombo:")
    colombo_hospitals = hospital_system.get_hospitals_by_location('Colombo')
    for _, hospital in colombo_hospitals.iterrows():
        print(f"   🏥 {hospital['name']}")
        print(f"      Category: {hospital['category']}")
        print(f"      Emergency: {hospital['emergency_hotline']}")
        print(f"      Contact: {hospital['contact']}")
        print()
    
    # Demo doctor search by location and clinic
    print("👨‍⚕️ MEDICAL OFFICERS BY LOCATION AND CLINIC")
    print("-" * 60)
    print("Medical Officers in Colombo - General Medicine Clinic:")
    colombo_doctors = hospital_system.get_doctors_by_location_and_clinic('Colombo', 'General Medicine')
    if not colombo_doctors.empty:
        for _, doctor in colombo_doctors.iterrows():
            print(f"   👨‍⚕️ {doctor['name']}")
            print(f"      Hospital: {doctor['hospital']}")
            print(f"      Qualification: {doctor['qualification']}")
            print(f"      Experience: {doctor['experience_years']} years")
            print(f"      SLMC Registration: {doctor['slmc_registration']}")
            print(f"      Morning Session: {'✅' if doctor['morning_session'] else '❌'}")
            print(f"      Afternoon Session: {'✅' if doctor['afternoon_session'] else '❌'}")
            print()
    
    # Demo clinic booking
    print("📅 CLINIC BOOKING DEMONSTRATION")
    print("-" * 60)
    if not colombo_doctors.empty:
        demo_doctor = colombo_doctors.iloc[0]
        print(f"Booking appointment with: {demo_doctor['name']}")
        print(f"Clinic: {demo_doctor['clinic']}")
        print(f"Hospital: {demo_doctor['hospital']}")
        print(f"Location: {demo_doctor['location']}")
        
        # Get available sessions
        available_sessions = hospital_system.get_available_sessions(demo_doctor['id'], datetime.now() + timedelta(days=2))
        print(f"Available Sessions: {', '.join(available_sessions)}")
        
        if available_sessions:
            # Book appointment
            booking_result = hospital_system.book_clinic_appointment(
                patient_name="Kumari Perera",
                patient_email="kumari.perera@email.com",
                patient_phone="+94-71-1234567",
                patient_age=45,
                doctor_id=demo_doctor['id'],
                appointment_date=datetime.now() + timedelta(days=2),
                session=available_sessions[0],
                special_notes="Regular checkup - government hospital visit"
            )
            
            if booking_result['success']:
                print("✅ BOOKING SUCCESSFUL!")
                print(f"   Booking ID: {booking_result['booking_id']}")
                print(f"   Queue Number: {booking_result['queue_number']}")
                print(f"   Cost: FREE (Government Hospital)")
                print(f"   Message: {booking_result['message']}")
            else:
                print(f"❌ BOOKING FAILED: {booking_result['error']}")
        print()
    
    # Demo search functionality
    print("🔍 ADVANCED SEARCH DEMONSTRATION")
    print("-" * 60)
    
    # Search by department
    print("Search: Cardiology specialists across all locations")
    cardiology_doctors = hospital_system.search_doctors(department='Cardiology')
    print(f"Found {len(cardiology_doctors)} Cardiology specialists:")
    for _, doctor in cardiology_doctors.head(3).iterrows():
        print(f"   👨‍⚕️ {doctor['name']} - {doctor['location']} ({doctor['hospital']})")
    print()
    
    # Search by location
    print("Search: All medical officers in Kandy")
    kandy_doctors = hospital_system.search_doctors(location='Kandy')
    print(f"Found {len(kandy_doctors)} medical officers in Kandy:")
    clinic_counts = kandy_doctors['clinic'].value_counts()
    for clinic, count in clinic_counts.items():
        print(f"   🏥 {clinic}: {count} medical officers")
    print()
    
    # Show free laboratory services
    print("🧪 FREE LABORATORY SERVICES")
    print("-" * 60)
    lab_tests = hospital_system.data['lab_tests']
    print("Available free tests in government hospitals:")
    for category in lab_tests['category'].unique():
        category_tests = lab_tests[lab_tests['category'] == category]
        print(f"\\n📋 {category}:")
        for _, test in category_tests.iterrows():
            print(f"   🧪 {test['name']}")
            print(f"      Sample: {test['sample_type']} | Report: {test['report_time']} | Cost: {test['cost']}")
    print()
    
    # Statistics and analytics
    print("📊 SYSTEM ANALYTICS")
    print("-" * 60)
    
    # Doctor distribution by location
    print("Medical Officers by Location:")
    location_stats = hospital_system.data['doctors'].groupby('location').size().sort_values(ascending=False)
    for location, count in location_stats.items():
        print(f"   📍 {location:15}: {count:2d} medical officers")
    print()
    
    # Department distribution
    print("Medical Officers by Department:")
    dept_stats = hospital_system.data['doctors'].groupby('department').size().sort_values(ascending=False)
    for dept, count in dept_stats.items():
        print(f"   🏥 {dept:20}: {count:2d} medical officers")
    print()
    
    # Hospital category distribution
    print("Hospitals by Category:")
    hospital_stats = hospital_system.data['hospitals'].groupby('category').size().sort_values(ascending=False)
    for category, count in hospital_stats.items():
        print(f"   🏥 {category:15}: {count:2d} hospitals")
    print()
    
    # Experience distribution
    print("Medical Officers by Experience:")
    experience_ranges = pd.cut(hospital_system.data['doctors']['experience_years'], 
                              bins=[0, 10, 20, 30], labels=['5-10 years', '11-20 years', '21+ years'])
    exp_stats = experience_ranges.value_counts()
    for exp_range, count in exp_stats.items():
        print(f"   👨‍⚕️ {exp_range:15}: {count:2d} medical officers")
    print()
    
    # Session availability
    print("Session Availability:")
    morning_count = hospital_system.data['doctors']['morning_session'].sum()
    afternoon_count = hospital_system.data['doctors']['afternoon_session'].sum()
    both_sessions = hospital_system.data['doctors'][
        (hospital_system.data['doctors']['morning_session']) & 
        (hospital_system.data['doctors']['afternoon_session'])
    ].shape[0]
    
    print(f"   🌅 Morning Session Available: {morning_count} medical officers")
    print(f"   🌆 Afternoon Session Available: {afternoon_count} medical officers")
    print(f"   🕐 Both Sessions Available: {both_sessions} medical officers")
    print()
    
    # Quality metrics
    print("📈 QUALITY METRICS")
    print("-" * 60)
    avg_rating = hospital_system.data['doctors']['rating'].mean()
    avg_experience = hospital_system.data['doctors']['experience_years'].mean()
    total_reviews = hospital_system.data['doctors']['reviews_count'].sum()
    
    print(f"⭐ Average Doctor Rating: {avg_rating:.1f}/5.0")
    print(f"👨‍⚕️ Average Experience: {avg_experience:.1f} years")
    print(f"📝 Total Patient Reviews: {total_reviews:,}")
    print(f"🏥 Hospital Network Coverage: {len(GovernmentHospitalDataGenerator.LOCATIONS)} major cities")
    print(f"💰 Healthcare Cost: FREE for all patients")
    print()
    
    # Key benefits
    print("🎉 KEY BENEFITS OF GOVERNMENT HOSPITAL SYSTEM")
    print("-" * 60)
    print("✅ Completely FREE healthcare services")
    print("✅ No consultation fees or charges")
    print("✅ Free laboratory tests and diagnostics")
    print("✅ Qualified medical officers with SLMC registration")
    print("✅ Comprehensive coverage across Sri Lanka")
    print("✅ 24/7 emergency services")
    print("✅ Queue-based fair appointment system")
    print("✅ Multiple clinic specialties available")
    print("✅ Government quality assurance")
    print("✅ Equal access for all citizens")
    print()
    
    print("✅ GOVERNMENT HOSPITAL SYSTEM DEMO COMPLETED!")
    print("🏥" + "="*80)
    print("   Thank you for exploring Sri Lankan Government Healthcare!")
    print("🏥" + "="*80)

if __name__ == "__main__":
    main()