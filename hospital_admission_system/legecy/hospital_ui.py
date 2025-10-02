"""
Hospital Admission Assistant - Streamlit UI
Interactive web interface for the hospital management system
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import random
import warnings
warnings.filterwarnings('ignore')

# Import the hospital backend system
try:
    from hospital_backend import (HospitalAdmissionAssistant, HospitalDataGenerator, 
                                  DoctorAppointment, LabTestAppointment, HealthCheckupAppointment,
                                  HospitalAppointmentManager)
except ImportError:
    st.error("❌ Could not import hospital backend. Please ensure hospital_backend.py is in the same directory.")
    st.stop()

# ============================================================================
# STREAMLIT APP CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="Hospital Admission Assistant",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #2E86AB;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #424242;
        text-align: center;
        margin-bottom: 2rem;
    }
    .service-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 4px solid #2E86AB;
        margin-bottom: 1rem;
    }
    .doctor-card {
        background-color: #ffffff;
        padding: 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
        border-left: 4px solid #28a745;
    }
    .test-card {
        background-color: #ffffff;
        padding: 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
        border-left: 4px solid #ffc107;
    }
    .package-card {
        background-color: #ffffff;
        padding: 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
        border-left: 4px solid #dc3545;
    }
    .stButton>button {
        width: 100%;
        background-color: #2E86AB;
        color: white;
    }
    .emergency-box {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# DATA LOADING & CACHING
# ============================================================================

@st.cache_data
def load_hospital_data():
    """Load all hospital data with caching"""
    try:
        system = HospitalAdmissionAssistant()
        return system
    except Exception as e:
        st.error(f"Error loading hospital data: {e}")
        return None

# Load hospital system
hospital_system = load_hospital_data()

if hospital_system is None:
    st.error("❌ Failed to initialize hospital system. Please check the backend.")
    st.stop()

# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================

st.sidebar.image("https://images.unsplash.com/photo-1632833239869-a37e3a5806d2?ixlib=rb-4.0.3&auto=format&fit=crop&w=300&q=80", width=100)
st.sidebar.title("🏥 Hospital Services")

# Service selection
service_type = st.sidebar.radio(
    "Select Required Service:",
    ["🏠 Home", "👨‍⚕️ OPD (Out-Patient Department)", "📋 Monthly Checkup", 
     "🧪 Lab Test", "🚨 Emergency", "📝 My Appointments", "⭐ Patient Feedback"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 Quick Stats")
st.sidebar.metric("Departments", len(HospitalDataGenerator.DEPARTMENTS))
st.sidebar.metric("Doctors Available", len(hospital_system.data['doctors']))
st.sidebar.metric("Lab Tests", len(hospital_system.data['lab_tests']))
st.sidebar.metric("Health Packages", len(hospital_system.data['health_packages']))

# Emergency contact
st.sidebar.markdown("---")
st.sidebar.markdown("### 🚨 Emergency Contacts")
st.sidebar.error("**Emergency Hotline: 1990**")
st.sidebar.info("**Hospital Reception: +94-11-2345678**")

# ============================================================================
# PAGE: HOME / MAIN SELECTION
# ============================================================================

if service_type == "🏠 Home":
    st.markdown("<div class='main-header'>🏥 Hospital Admission Assistant</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub-header'>Your Gateway to Quality Healthcare Services</div>", unsafe_allow_html=True)
    
    # Service overview
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.info("👨‍⚕️ **OPD Services**\nConsult with specialist doctors across 12 departments")
    
    with col2:
        st.success("📋 **Health Checkups**\n8 comprehensive health packages for all ages")
    
    with col3:
        st.warning("🧪 **Lab Tests**\n22+ diagnostic tests with modern equipment")
    
    with col4:
        st.error("🚨 **Emergency**\n24/7 emergency medical services")
    
    st.markdown("---")
    
    # Featured departments
    st.header("🏥 Our Medical Departments")
    
    # Create columns for departments
    dept_cols = st.columns(3)
    for idx, dept in enumerate(HospitalDataGenerator.DEPARTMENTS[:9]):  # Show first 9 departments
        with dept_cols[idx % 3]:
            dept_docs = hospital_system.get_doctors_by_department(dept)
            avg_rating = dept_docs['rating'].mean() if len(dept_docs) > 0 else 0
            avg_fee = dept_docs['consultation_fee'].mean() if len(dept_docs) > 0 else 0
            
            st.markdown(f"""
            <div class='service-card'>
                <h4>{dept}</h4>
                <p>👨‍⚕️ {len(dept_docs)} Doctors Available</p>
                <p>⭐ {avg_rating:.1f} Average Rating</p>
                <p>💰 LKR {avg_fee:.0f} Average Fee</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Today's availability
    st.header("📅 Today's Doctor Availability")
    
    available_doctors = hospital_system.data['doctors'][hospital_system.data['doctors']['is_available'] == True]
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🌅 Morning Slots Available")
        morning_docs = available_doctors[available_doctors['available_slots'].str.contains('AM', na=False)][:5]
        for _, doc in morning_docs.iterrows():
            st.write(f"**{doc['name']}** - {doc['department']}")
            st.write(f"⭐ {doc['rating']} | LKR {doc['consultation_fee']}")
            st.write("---")
    
    with col2:
        st.subheader("🌆 Evening Slots Available")
        evening_docs = available_doctors[available_doctors['available_slots'].str.contains('PM', na=False)][:5]
        for _, doc in evening_docs.iterrows():
            st.write(f"**{doc['name']}** - {doc['department']}")
            st.write(f"⭐ {doc['rating']} | LKR {doc['consultation_fee']}")
            st.write("---")
    
    # Quick actions
    st.markdown("---")
    st.header("🚀 Quick Actions")
    
    quick_col1, quick_col2, quick_col3 = st.columns(3)
    
    with quick_col1:
        if st.button("📅 Book Doctor Appointment", type="primary"):
            st.session_state['quick_action'] = 'opd'
            st.rerun()
    
    with quick_col2:
        if st.button("🧪 Schedule Lab Test", type="primary"):
            st.session_state['quick_action'] = 'lab'
            st.rerun()
    
    with quick_col3:
        if st.button("📋 Book Health Checkup", type="primary"):
            st.session_state['quick_action'] = 'checkup'
            st.rerun()

# ============================================================================
# PAGE: OPD (OUT-PATIENT DEPARTMENT)
# ============================================================================

elif service_type == "👨‍⚕️ OPD (Out-Patient Department)":
    st.title("👨‍⚕️ Out-Patient Department (OPD)")
    st.markdown("**Consult with our specialist doctors across various medical departments**")
    
    # Department filter
    col1, col2 = st.columns(2)
    
    with col1:
        selected_department = st.selectbox(
            "Select Department",
            ["All Departments"] + HospitalDataGenerator.DEPARTMENTS
        )
    
    with col2:
        max_fee = st.slider("Maximum Consultation Fee (LKR)", 0, 10000, 8000, 500)
    
    # Get doctors based on filters
    if selected_department == "All Departments":
        filtered_doctors = hospital_system.data['doctors']
    else:
        filtered_doctors = hospital_system.get_doctors_by_department(selected_department)
    
    # Apply fee filter
    filtered_doctors = filtered_doctors[filtered_doctors['consultation_fee'] <= max_fee]
    
    # Sort by rating
    filtered_doctors = filtered_doctors.sort_values('rating', ascending=False)
    
    st.markdown("---")
    st.subheader(f"👨‍⚕️ Available Doctors ({len(filtered_doctors)} found)")
    
    if len(filtered_doctors) > 0:
        # Display doctors
        for idx, (_, doctor) in enumerate(filtered_doctors.iterrows()):
            with st.expander(f"⭐ {doctor['rating']} - Dr. {doctor['name']} ({doctor['department']})"):
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.write(f"**Department:** {doctor['department']}")
                    st.write(f"**Qualification:** {doctor['qualification']}")
                    st.write(f"**Experience:** {doctor['experience_years']} years")
                
                with col2:
                    st.write(f"**Rating:** ⭐ {doctor['rating']} ({doctor['reviews_count']} reviews)")
                    st.write(f"**Consultation Fee:** LKR {doctor['consultation_fee']}")
                    st.write(f"**Available Days:** {doctor['available_days']}")
                
                with col3:
                    st.write(f"**Available Slots:** {doctor['available_slots']}")
                    available_status = "✅ Available" if doctor['is_available'] else "❌ Not Available"
                    st.write(f"**Status:** {available_status}")
                
                # Booking section
                if doctor['is_available']:
                    st.markdown("### 📅 Book Appointment")
                    
                    booking_col1, booking_col2 = st.columns(2)
                    
                    with booking_col1:
                        patient_name = st.text_input("Patient Name*", key=f"name_{doctor['id']}")
                        patient_email = st.text_input("Email Address*", key=f"email_{doctor['id']}")
                        patient_phone = st.text_input("Phone Number*", key=f"phone_{doctor['id']}")
                        patient_age = st.number_input("Age*", min_value=1, max_value=120, value=30, key=f"age_{doctor['id']}")
                    
                    with booking_col2:
                        appointment_date = st.date_input("Appointment Date*", 
                                                       min_value=datetime.now().date(),
                                                       value=datetime.now().date() + timedelta(days=1),
                                                       key=f"date_{doctor['id']}")
                        
                        # Available slots for this doctor
                        available_slots = doctor['available_slots'].split(', ')
                        time_slot = st.selectbox("Time Slot*", available_slots, key=f"slot_{doctor['id']}")
                        
                        special_notes = st.text_area("Special Notes (Optional)", 
                                                    placeholder="Any specific health concerns or requests...",
                                                    key=f"notes_{doctor['id']}")
                    
                    # Booking button
                    if st.button(f"📅 Book Appointment with Dr. {doctor['name']}", key=f"book_{doctor['id']}", type="primary"):
                        if patient_name and patient_email and patient_phone:
                            # Make appointment
                            result = hospital_system.book_doctor_appointment(
                                patient_name=patient_name,
                                patient_email=patient_email,
                                patient_phone=patient_phone,
                                patient_age=patient_age,
                                doctor_id=doctor['id'],
                                appointment_date=appointment_date,
                                time_slot=time_slot,
                                special_notes=special_notes
                            )
                            
                            if result['success']:
                                st.success(f"✅ Appointment booked successfully!")
                                st.info(f"🎫 **Booking ID:** {result['appointment_id']}")
                                st.info(f"👨‍⚕️ **Doctor:** Dr. {doctor['name']} ({doctor['department']})")
                                st.info(f"📅 **Date & Time:** {appointment_date} at {time_slot}")
                                st.info(f"💰 **Consultation Fee:** LKR {doctor['consultation_fee']}")
                                st.balloons()
                            else:
                                st.error(f"❌ {result['message']}")
                        else:
                            st.warning("Please fill in all required fields (marked with *)")
                else:
                    st.info("📅 This doctor is currently not available for appointments.")
    else:
        st.info("No doctors found matching your criteria. Please adjust your filters.")
    
    # Doctor timetable summary
    st.markdown("---")
    st.header("📋 Doctor Timetable Summary")
    
    # Show timetable for selected department
    if selected_department != "All Departments":
        dept_doctors = hospital_system.get_doctors_by_department(selected_department)
        
        if len(dept_doctors) > 0:
            timetable_data = []
            for _, doc in dept_doctors.iterrows():
                timetable_data.append({
                    'Doctor': doc['name'],
                    'Department': doc['department'],
                    'Available Days': doc['available_days'],
                    'Time Slots': doc['available_slots'],
                    'Fee (LKR)': doc['consultation_fee'],
                    'Rating': doc['rating']
                })
            
            timetable_df = pd.DataFrame(timetable_data)
            st.dataframe(timetable_df, use_container_width=True)

# ============================================================================
# PAGE: MONTHLY CHECKUP
# ============================================================================

elif service_type == "📋 Monthly Checkup":
    st.title("📋 Monthly Health Checkup Packages")
    st.markdown("**Comprehensive health screening packages tailored for your wellness needs**")
    
    # Package filters
    col1, col2 = st.columns(2)
    
    with col1:
        max_price = st.slider("Maximum Package Price (LKR)", 0, 30000, 25000, 1000)
    
    with col2:
        age_filter = st.selectbox("Age Group", ["All Ages", "18+ years", "25-60 years", "60+ years"])
    
    # Get packages based on filters
    filtered_packages = hospital_system.data['health_packages']
    filtered_packages = filtered_packages[filtered_packages['price'] <= max_price]
    
    if age_filter != "All Ages":
        filtered_packages = filtered_packages[filtered_packages['age_group'].str.contains(age_filter, case=False, na=False)]
    
    # Sort by rating
    filtered_packages = filtered_packages.sort_values('rating', ascending=False)
    
    st.markdown("---")
    st.subheader(f"📋 Available Health Packages ({len(filtered_packages)} found)")
    
    if len(filtered_packages) > 0:
        for idx, (_, package) in enumerate(filtered_packages.iterrows()):
            with st.expander(f"⭐ {package['rating']} - {package['name']} - LKR {package['price']:,}"):
                
                # Package details
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown(f"**Description:** {package['description']}")
                    st.markdown(f"**Total Tests:** {package['total_tests']}")
                    st.markdown(f"**Duration:** {package['duration']}")
                    st.markdown(f"**Age Group:** {package['age_group']}")
                
                with col2:
                    st.markdown(f"**Price:** LKR {package['price']:,}")
                    st.markdown(f"**Rating:** ⭐ {package['rating']} ({package['reviews_count']} reviews)")
                    value_per_test = package['price'] / package['total_tests']
                    st.markdown(f"**Value:** LKR {value_per_test:.0f} per test")
                
                # Tests included
                st.markdown("**Tests Included:**")
                st.write(package['tests_included'])
                
                # Booking section
                st.markdown("### 📅 Schedule Your Checkup")
                
                booking_col1, booking_col2 = st.columns(2)
                
                with booking_col1:
                    patient_name = st.text_input("Patient Name*", key=f"pkg_name_{package['id']}")
                    patient_email = st.text_input("Email Address*", key=f"pkg_email_{package['id']}")
                    patient_phone = st.text_input("Phone Number*", key=f"pkg_phone_{package['id']}")
                    patient_age = st.number_input("Age*", min_value=1, max_value=120, value=35, key=f"pkg_age_{package['id']}")
                
                with booking_col2:
                    checkup_date = st.date_input("Checkup Date*", 
                                               min_value=datetime.now().date(),
                                               value=datetime.now().date() + timedelta(days=3),
                                               key=f"pkg_date_{package['id']}")
                    
                    time_slots = ["8:00 AM", "9:00 AM", "10:00 AM", "11:00 AM"]
                    time_slot = st.selectbox("Preferred Time*", time_slots, key=f"pkg_slot_{package['id']}")
                    
                    special_notes = st.text_area("Special Notes (Optional)", 
                                                placeholder="Any health conditions or special requirements...",
                                                key=f"pkg_notes_{package['id']}")
                
                # Booking button
                if st.button(f"📅 Book {package['name']}", key=f"pkg_book_{package['id']}", type="primary"):
                    if patient_name and patient_email and patient_phone:
                        # Make appointment
                        result = hospital_system.book_health_checkup(
                            patient_name=patient_name,
                            patient_email=patient_email,
                            patient_phone=patient_phone,
                            patient_age=patient_age,
                            package_id=package['id'],
                            appointment_date=checkup_date,
                            time_slot=time_slot,
                            special_notes=special_notes
                        )
                        
                        if result['success']:
                            st.success(f"✅ Health checkup scheduled successfully!")
                            st.info(f"🎫 **Booking ID:** {result['appointment_id']}")
                            st.info(f"📋 **Package:** {package['name']}")
                            st.info(f"📅 **Date & Time:** {checkup_date} at {time_slot}")
                            st.info(f"💰 **Package Price:** LKR {package['price']:,}")
                            st.info(f"⏱️ **Estimated Duration:** {package['duration']}")
                            st.balloons()
                            
                            # Display preparation instructions
                            st.markdown("### 📝 Preparation Instructions")
                            st.info("🔹 Fast for 8-12 hours before your checkup (for blood tests)")
                            st.info("🔹 Bring a valid ID and previous medical reports")
                            st.info("🔹 Arrive 15 minutes early for registration")
                            st.info("🔹 Wear comfortable clothing")
                        else:
                            st.error(f"❌ {result['message']}")
                    else:
                        st.warning("Please fill in all required fields (marked with *)")
    
    else:
        st.info("No health packages found matching your criteria. Please adjust your filters.")
    
    # Package comparison
    st.markdown("---")
    st.header("📊 Package Comparison")
    
    if len(filtered_packages) > 1:
        comparison_data = []
        for _, pkg in filtered_packages.iterrows():
            comparison_data.append({
                'Package': pkg['name'],
                'Price (LKR)': f"{pkg['price']:,}",
                'Tests': pkg['total_tests'],
                'Rating': pkg['rating'],
                'Age Group': pkg['age_group'],
                'Value per Test': f"{pkg['price']/pkg['total_tests']:.0f}"
            })
        
        comparison_df = pd.DataFrame(comparison_data)
        st.dataframe(comparison_df, use_container_width=True)
    
    # Patient testimonials
    st.markdown("---")
    st.header("⭐ Patient Testimonials")
    
    package_reviews = hospital_system.get_patient_reviews('Health Package')
    if len(package_reviews) > 0:
        testimonial_cols = st.columns(2)
        
        for idx, (_, review) in enumerate(package_reviews.head(6).iterrows()):
            with testimonial_cols[idx % 2]:
                st.markdown(f"""
                <div class='package-card'>
                    <h5>⭐ {review['rating']}/5 - {review['patient_name']}</h5>
                    <p>"{review['review_text']}"</p>
                    <small>📅 {review['date']}</small>
                </div>
                """, unsafe_allow_html=True)

# ============================================================================
# PAGE: LAB TEST
# ============================================================================

elif service_type == "🧪 Lab Test":
    st.title("🧪 Laboratory Tests")
    st.markdown("**Comprehensive diagnostic tests with modern equipment and expert analysis**")
    
    # Test filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        test_category = st.selectbox(
            "Test Category",
            ["All Categories"] + list(hospital_system.data['lab_tests']['category'].unique())
        )
    
    with col2:
        max_test_price = st.slider("Maximum Test Price (LKR)", 0, 6000, 5000, 250)
    
    with col3:
        search_test = st.text_input("🔍 Search Tests", placeholder="Enter test name...")
    
    # Get tests based on filters
    if test_category == "All Categories":
        filtered_tests = hospital_system.data['lab_tests']
    else:
        filtered_tests = hospital_system.search_lab_tests(category=test_category)
    
    # Apply price filter
    filtered_tests = filtered_tests[filtered_tests['price'] <= max_test_price]
    
    # Apply search filter
    if search_test:
        filtered_tests = filtered_tests[filtered_tests['name'].str.contains(search_test, case=False, na=False)]
    
    # Sort by rating
    filtered_tests = filtered_tests.sort_values('rating', ascending=False)
    
    st.markdown("---")
    st.subheader(f"🧪 Available Tests ({len(filtered_tests)} found)")
    
    if len(filtered_tests) > 0:
        # Test categories tabs
        categories = filtered_tests['category'].unique()
        
        if len(categories) > 1:
            selected_cat = st.selectbox("View by Category", ["All"] + list(categories))
            if selected_cat != "All":
                display_tests = filtered_tests[filtered_tests['category'] == selected_cat]
            else:
                display_tests = filtered_tests
        else:
            display_tests = filtered_tests
        
        for idx, (_, test) in enumerate(display_tests.iterrows()):
            with st.expander(f"⭐ {test['rating']} - {test['name']} - LKR {test['price']}"):
                
                # Test details
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown(f"**Category:** {test['category']}")
                    st.markdown(f"**Price:** LKR {test['price']}")
                    st.markdown(f"**Sample Type:** {test['sample_type']}")
                    st.markdown(f"**Rating:** ⭐ {test['rating']} ({test['reviews_count']} reviews)")
                
                with col2:
                    st.markdown(f"**Requirements:** {test['requirements']}")
                    st.markdown(f"**Report Time:** {test['report_time']}")
                    fasting_required = "Yes" if 'fasting' in test['requirements'].lower() else "No"
                    st.markdown(f"**Fasting Required:** {fasting_required}")
                
                # Important information
                if 'fasting' in test['requirements'].lower():
                    st.warning("⚠️ **Important:** This test requires fasting (8-12 hours). Do not eat or drink anything except water before the test.")
                
                # Booking section
                st.markdown("### 📅 Schedule Lab Test")
                
                booking_col1, booking_col2 = st.columns(2)
                
                with booking_col1:
                    patient_name = st.text_input("Patient Name*", key=f"test_name_{test['id']}")
                    patient_email = st.text_input("Email Address*", key=f"test_email_{test['id']}")
                    patient_phone = st.text_input("Phone Number*", key=f"test_phone_{test['id']}")
                    patient_age = st.number_input("Age*", min_value=1, max_value=120, value=30, key=f"test_age_{test['id']}")
                
                with booking_col2:
                    test_date = st.date_input("Test Date*", 
                                            min_value=datetime.now().date(),
                                            value=datetime.now().date() + timedelta(days=1),
                                            key=f"test_date_{test['id']}")
                    
                    test_time_slots = ["7:00 AM", "8:00 AM", "9:00 AM", "10:00 AM", "2:00 PM", "3:00 PM"]
                    time_slot = st.selectbox("Time Slot*", test_time_slots, key=f"test_slot_{test['id']}")
                    
                    special_notes = st.text_area("Special Notes (Optional)", 
                                                placeholder="Any medical conditions or concerns...",
                                                key=f"test_notes_{test['id']}")
                
                # Booking button
                if st.button(f"📅 Book {test['name']}", key=f"test_book_{test['id']}", type="primary"):
                    if patient_name and patient_email and patient_phone:
                        # Make appointment
                        result = hospital_system.book_lab_test(
                            patient_name=patient_name,
                            patient_email=patient_email,
                            patient_phone=patient_phone,
                            patient_age=patient_age,
                            test_id=test['id'],
                            appointment_date=test_date,
                            time_slot=time_slot,
                            special_notes=special_notes
                        )
                        
                        if result['success']:
                            st.success(f"✅ Lab test scheduled successfully!")
                            st.info(f"🎫 **Booking ID:** {result['appointment_id']}")
                            st.info(f"🧪 **Test:** {test['name']}")
                            st.info(f"📅 **Date & Time:** {test_date} at {time_slot}")
                            st.info(f"💰 **Test Price:** LKR {test['price']}")
                            st.info(f"📋 **Report Ready:** {test['report_time']}")
                            
                            # Show preparation instructions
                            if 'fasting' in test['requirements'].lower():
                                st.warning("🔸 **Remember to fast for 8-12 hours before your test**")
                            
                            st.balloons()
                        else:
                            st.error(f"❌ {result['message']}")
                    else:
                        st.warning("Please fill in all required fields (marked with *)")
    
    else:
        st.info("No lab tests found matching your criteria. Please adjust your filters.")
    
    # Test information and pricing
    st.markdown("---")
    st.header("📋 Available Tests & Pricing")
    
    # Display all tests in a table
    if len(filtered_tests) > 0:
        display_columns = ['name', 'category', 'price', 'sample_type', 'report_time', 'rating']
        test_table = filtered_tests[display_columns].copy()
        test_table.columns = ['Test Name', 'Category', 'Price (LKR)', 'Sample Type', 'Report Time', 'Rating']
        
        st.dataframe(test_table, use_container_width=True, height=400)
        
        # Download option
        csv_data = test_table.to_csv(index=False)
        st.download_button(
            label="📥 Download Test List as CSV",
            data=csv_data,
            file_name="lab_tests.csv",
            mime="text/csv"
        )
    
    # Lab service ratings
    st.markdown("---")
    st.header("⭐ Lab Service Ratings")
    
    lab_reviews = hospital_system.get_patient_reviews('Lab Test')
    if len(lab_reviews) > 0:
        review_cols = st.columns(3)
        
        for idx, (_, review) in enumerate(lab_reviews.head(9).iterrows()):
            with review_cols[idx % 3]:
                st.markdown(f"""
                <div class='test-card'>
                    <h6>⭐ {review['rating']}/5 - {review['patient_name']}</h6>
                    <p>"{review['review_text']}"</p>
                    <small>📅 {review['date']}</small>
                </div>
                """, unsafe_allow_html=True)
    
    # View/Download reports section
    st.markdown("---")
    st.header("📋 View/Download Reports")
    
    with st.expander("📄 Access Your Lab Reports"):
        st.markdown("**To view or download your lab reports:**")
        
        report_email = st.text_input("Enter your email address", key="report_email")
        report_booking_id = st.text_input("Enter your booking ID", key="report_booking_id")
        
        if st.button("🔍 Search Reports"):
            if report_email and report_booking_id:
                # Check if appointment exists
                appointment = hospital_system.appointment_manager.get_appointment_by_id(report_booking_id)
                
                if appointment and appointment['patient_email'] == report_email:
                    if appointment['appointment_type'] == 'LabTestAppointment':
                        st.success("✅ Report found!")
                        
                        # Generate sample report
                        sample_results = f"""
Test Results for {appointment['service_name']}:

• All parameters within normal range
• No abnormal findings detected
• Recommendations: Follow up with your doctor
• For detailed analysis, consult with your physician

Note: This is a sample report for demonstration purposes.
                        """
                        
                        report_result = hospital_system.appointment_manager.generate_lab_report(
                            report_booking_id, sample_results
                        )
                        
                        if report_result['success']:
                            st.info(f"📄 Report generated at: {report_result['report_path']}")
                            
                            # Display report content
                            with open(report_result['report_path'], 'r') as f:
                                report_content = f.read()
                            
                            st.text_area("Your Lab Report:", report_content, height=300)
                            
                            # Download button
                            st.download_button(
                                label="📥 Download Report",
                                data=report_content,
                                file_name=f"lab_report_{report_booking_id}.txt",
                                mime="text/plain"
                            )
                        else:
                            st.error(f"❌ {report_result['message']}")
                    else:
                        st.error("❌ This booking ID is not for a lab test.")
                else:
                    st.error("❌ No matching report found. Please check your email and booking ID.")
            else:
                st.warning("Please enter both email and booking ID.")

# ============================================================================
# PAGE: EMERGENCY
# ============================================================================

elif service_type == "🚨 Emergency":
    st.title("🚨 Emergency Services")
    
    # Emergency alert
    st.markdown("""
    <div class='emergency-box'>
        <h2>🚨 EMERGENCY HOTLINE: 1990</h2>
        <p><strong>For life-threatening emergencies, call immediately!</strong></p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.header("🏥 Emergency Contacts")
        
        st.error("**🚨 Emergency Hotline:** 1990")
        st.info("**🏥 Hospital Reception:** +94-11-2345678")
        st.info("**🚑 Ambulance Service:** +94-11-2345679")
        st.info("**🩺 Emergency Doctor:** +94-77-1234567")
        
        st.markdown("### 🕐 Emergency Department Hours")
        st.success("**24/7 Emergency Services Available**")
        st.write("Our emergency department is open round the clock with:")
        st.write("• Emergency physicians on duty")
        st.write("• ICU facilities")
        st.write("• Surgical team on standby")
        st.write("• Laboratory services")
        st.write("• Radiology services")
    
    with col2:
        st.header("🚑 Emergency Procedures")
        
        st.markdown("### When to Visit Emergency")
        st.write("🔸 Severe chest pain or heart attack symptoms")
        st.write("🔸 Difficulty breathing or severe asthma")
        st.write("🔸 Severe injuries or fractures")
        st.write("🔸 High fever with severe symptoms")
        st.write("🔸 Stroke symptoms")
        st.write("🔸 Severe allergic reactions")
        st.write("🔸 Poisoning or overdose")
        
        st.markdown("### What to Bring")
        st.write("📋 Valid identification")
        st.write("💊 Current medications list")
        st.write("🏥 Previous medical reports")
        st.write("💳 Insurance information")
    
    # Emergency services available
    st.markdown("---")
    st.header("🏥 Emergency Services Available")
    
    emergency_services = [
        {"service": "Emergency Medicine", "availability": "24/7", "contact": "+94-11-2345678"},
        {"service": "Trauma Surgery", "availability": "24/7", "contact": "+94-11-2345679"},
        {"service": "Cardiac Emergency", "availability": "24/7", "contact": "+94-11-2345680"},
        {"service": "Stroke Unit", "availability": "24/7", "contact": "+94-11-2345681"},
        {"service": "ICU Services", "availability": "24/7", "contact": "+94-11-2345682"},
        {"service": "Emergency Lab", "availability": "24/7", "contact": "+94-11-2345683"},
        {"service": "Emergency Radiology", "availability": "24/7", "contact": "+94-11-2345684"}
    ]
    
    service_cols = st.columns(2)
    
    for idx, service in enumerate(emergency_services):
        with service_cols[idx % 2]:
            st.markdown(f"""
            <div class='service-card'>
                <h4>🚨 {service['service']}</h4>
                <p>⏰ {service['availability']}</p>
                <p>📞 {service['contact']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Emergency appointment booking
    st.markdown("---")
    st.header("📅 Emergency Consultation Booking")
    
    st.info("For non-life-threatening emergencies, you can book a priority consultation")
    
    emergency_col1, emergency_col2 = st.columns(2)
    
    with emergency_col1:
        emergency_name = st.text_input("Patient Name*", key="emergency_name")
        emergency_email = st.text_input("Email Address*", key="emergency_email")
        emergency_phone = st.text_input("Phone Number*", key="emergency_phone")
        emergency_age = st.number_input("Age*", min_value=1, max_value=120, value=30, key="emergency_age")
    
    with emergency_col2:
        emergency_type = st.selectbox("Emergency Type", [
            "Minor Injury", "Fever/Infection", "Allergic Reaction", 
            "Digestive Issues", "Respiratory Problem", "Other"
        ])
        urgency_level = st.selectbox("Urgency Level", ["High", "Medium", "Low"])
        emergency_symptoms = st.text_area("Describe Symptoms*", 
                                        placeholder="Please describe your symptoms in detail...")
    
    if st.button("🚨 Book Emergency Consultation", type="primary"):
        if emergency_name and emergency_email and emergency_phone and emergency_symptoms:
            # Find available emergency doctor
            emergency_doctors = hospital_system.data['doctors'][
                hospital_system.data['doctors']['department'] == 'Emergency Medicine'
            ]
            
            if len(emergency_doctors) > 0:
                doctor = emergency_doctors.iloc[0]
                
                # Book emergency appointment for today
                result = hospital_system.book_doctor_appointment(
                    patient_name=emergency_name,
                    patient_email=emergency_email,
                    patient_phone=emergency_phone,
                    patient_age=emergency_age,
                    doctor_id=doctor['id'],
                    appointment_date=datetime.now().date(),
                    time_slot="Emergency Slot",
                    special_notes=f"Emergency Type: {emergency_type}, Urgency: {urgency_level}, Symptoms: {emergency_symptoms}"
                )
                
                if result['success']:
                    st.success("🚨 Emergency consultation booked!")
                    st.info(f"🎫 **Emergency Booking ID:** {result['appointment_id']}")
                    st.info(f"👨‍⚕️ **Doctor:** Dr. {doctor['name']}")
                    st.info(f"📅 **Date:** Today")
                    st.info("⏰ **Please arrive at the hospital immediately**")
                    st.warning("🏥 **Report to Emergency Reception with this booking ID**")
                else:
                    st.error(f"❌ {result['message']}")
            else:
                st.error("❌ No emergency doctors available at the moment. Please call the emergency hotline.")
        else:
            st.warning("Please fill in all required fields.")

# ============================================================================
# PAGE: MY APPOINTMENTS
# ============================================================================

elif service_type == "📝 My Appointments":
    st.title("📝 My Appointments")
    st.markdown("**View and manage your hospital appointments**")
    
    # Patient lookup
    st.header("🔍 Find Your Appointments")
    patient_email = st.text_input("Enter your email address", placeholder="your.email@example.com")
    
    if patient_email:
        appointments = hospital_system.get_patient_appointments(patient_email)
        
        if appointments:
            st.success(f"Found {len(appointments)} appointment(s)")
            
            # Display appointments
            for appointment in appointments:
                appointment_type = appointment.get('appointment_type', 'Unknown')
                service_name = appointment.get('service_name', 'Unknown Service')
                
                with st.expander(f"📋 {service_name} - {appointment['appointment_id']}", expanded=True):
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.write(f"**Type:** {appointment_type.replace('Appointment', '')}")
                        st.write(f"**Service:** {service_name}")
                        st.write(f"**Status:** {appointment['status']}")
                    
                    with col2:
                        st.write(f"**Date:** {appointment['appointment_date'][:10]}")
                        if 'time_slot' in appointment:
                            st.write(f"**Time:** {appointment['time_slot']}")
                        st.write(f"**Patient Age:** {appointment['patient_age']}")
                    
                    with col3:
                        # Show cost based on appointment type
                        if 'consultation_fee' in appointment:
                            st.write(f"**Fee:** LKR {appointment['consultation_fee']}")
                        elif 'test_price' in appointment:
                            st.write(f"**Test Price:** LKR {appointment['test_price']}")
                        elif 'package_price' in appointment:
                            st.write(f"**Package Price:** LKR {appointment['package_price']}")
                        
                        # Special information based on type
                        if appointment_type == 'LabTestAppointment':
                            if 'requirements' in appointment:
                                st.write(f"**Requirements:** {appointment['requirements']}")
                            if 'report_ready_date' in appointment:
                                st.write(f"**Report Ready:** {appointment['report_ready_date'][:10]}")
                        elif appointment_type == 'DoctorAppointment':
                            if 'department' in appointment:
                                st.write(f"**Department:** {appointment['department']}")
                        elif appointment_type == 'HealthCheckupAppointment':
                            if 'total_tests' in appointment:
                                st.write(f"**Total Tests:** {appointment['total_tests']}")
                            if 'duration' in appointment:
                                st.write(f"**Duration:** {appointment['duration']}")
                    
                    # Show special notes if any
                    if appointment.get('special_notes'):
                        st.markdown(f"**Special Notes:** {appointment['special_notes']}")
                    
                    # Action buttons
                    button_col1, button_col2 = st.columns(2)
                    
                    with button_col1:
                        if appointment['status'] == 'Confirmed':
                            if st.button(f"❌ Cancel Appointment", key=f"cancel_{appointment['appointment_id']}"):
                                result = hospital_system.cancel_appointment(appointment['appointment_id'])
                                if result['success']:
                                    st.success("Appointment cancelled successfully!")
                                    st.rerun()
                                else:
                                    st.error(f"Error cancelling appointment: {result['message']}")
                    
                    with button_col2:
                        # Show different actions based on appointment type
                        if appointment_type == 'LabTestAppointment' and appointment['status'] == 'Confirmed':
                            # Check if report is ready
                            appointment_date = datetime.fromisoformat(appointment['appointment_date'])
                            if datetime.now().date() > appointment_date.date():
                                st.info("📄 Report may be ready. Check in Lab Test section.")
                        elif appointment_type == 'HealthCheckupAppointment':
                            # Show checkup preparation info
                            if st.button(f"📋 View Preparation Guide", key=f"prep_{appointment['appointment_id']}"):
                                st.info("📋 **Preparation for Health Checkup:**")
                                st.write("• Fast for 8-12 hours before your appointment")
                                st.write("• Bring valid ID and previous medical reports")
                                st.write("• Arrive 15 minutes early")
                                st.write("• Wear comfortable clothing")
        else:
            st.info("No appointments found for this email address.")
    
    # Appointment statistics
    st.markdown("---")
    st.header("📊 Appointment Statistics")
    
    try:
        all_appointments = hospital_system.appointment_manager.get_all_appointments()
        
        if all_appointments:
            appointments_df = pd.DataFrame(all_appointments)
            
            total_appointments = len(appointments_df)
            confirmed_appointments = len(appointments_df[appointments_df['status'] == 'Confirmed'])
            cancelled_appointments = len(appointments_df[appointments_df['status'] == 'Cancelled'])
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Total Appointments", total_appointments)
            with col2:
                st.metric("Confirmed", confirmed_appointments)
            with col3:
                st.metric("Cancelled", cancelled_appointments)
            
            # Recent appointments
            st.subheader("Recent Appointments")
            recent = all_appointments[-5:] if len(all_appointments) > 5 else all_appointments
            for appointment in reversed(recent):
                appointment_type = appointment.get('appointment_type', 'Unknown').replace('Appointment', '')
                service_name = appointment.get('service_name', 'Unknown')
                st.write(f"• {appointment_type} - {service_name} ({appointment['status']})")
        else:
            st.info("No appointments in the system yet.")
    
    except Exception as e:
        st.error(f"Error loading appointment statistics: {str(e)}")

# ============================================================================
# PAGE: PATIENT FEEDBACK
# ============================================================================

elif service_type == "⭐ Patient Feedback":
    st.title("⭐ Patient Feedback & Reviews")
    st.markdown("**Share your experience and read what other patients say about our services**")
    
    # Feedback tabs
    feedback_tab1, feedback_tab2 = st.tabs(["📝 Submit Feedback", "👥 Patient Reviews"])
    
    with feedback_tab1:
        st.header("📝 Submit Your Feedback")
        
        feedback_col1, feedback_col2 = st.columns(2)
        
        with feedback_col1:
            feedback_name = st.text_input("Your Name*")
            feedback_email = st.text_input("Email Address*")
            service_type_feedback = st.selectbox("Service Used", ["OPD", "Lab Test", "Health Package", "Emergency"])
            rating = st.select_slider("Overall Rating", options=[1, 2, 3, 4, 5], value=5, format_func=lambda x: "⭐" * x)
        
        with feedback_col2:
            doctor_name = st.text_input("Doctor/Service Name (Optional)")
            visit_date = st.date_input("Visit Date", value=datetime.now().date() - timedelta(days=1))
            would_recommend = st.radio("Would you recommend our hospital?", ["Yes", "No", "Maybe"])
        
        feedback_text = st.text_area("Your Feedback*", 
                                   placeholder="Please share your experience with our hospital services...",
                                   height=100)
        
        improvement_suggestions = st.text_area("Suggestions for Improvement (Optional)",
                                             placeholder="How can we improve our services?",
                                             height=80)
        
        if st.button("📤 Submit Feedback", type="primary"):
            if feedback_name and feedback_email and feedback_text:
                # Simulate saving feedback
                feedback_data = {
                    'name': feedback_name,
                    'email': feedback_email,
                    'service_type': service_type_feedback,
                    'rating': rating,
                    'doctor_name': doctor_name,
                    'visit_date': visit_date.strftime('%Y-%m-%d'),
                    'would_recommend': would_recommend,
                    'feedback': feedback_text,
                    'suggestions': improvement_suggestions,
                    'submission_date': datetime.now().strftime('%Y-%m-%d %H:%M')
                }
                
                st.success("✅ Thank you for your feedback!")
                st.info("📧 We appreciate your input and will use it to improve our services.")
                st.balloons()
                
                # Show submitted feedback
                with st.expander("📋 Your Submitted Feedback", expanded=True):
                    st.write(f"**Name:** {feedback_name}")
                    st.write(f"**Service:** {service_type_feedback}")
                    st.write(f"**Rating:** {'⭐' * rating}")
                    st.write(f"**Would Recommend:** {would_recommend}")
                    st.write(f"**Feedback:** {feedback_text}")
                    if improvement_suggestions:
                        st.write(f"**Suggestions:** {improvement_suggestions}")
            else:
                st.warning("Please fill in all required fields (marked with *)")
    
    with feedback_tab2:
        st.header("👥 Patient Reviews")
        
        # Filter reviews
        review_filter = st.selectbox("Filter by Service", ["All Services", "OPD", "Lab Test", "Health Package"])
        
        # Get reviews
        if review_filter == "All Services":
            reviews = hospital_system.data['reviews']
        else:
            reviews = hospital_system.get_patient_reviews(review_filter)
        
        st.subheader(f"Patient Reviews ({len(reviews)} reviews)")
        
        if len(reviews) > 0:
            # Calculate review statistics
            avg_rating = reviews['rating'].mean()
            rating_counts = reviews['rating'].value_counts().sort_index(ascending=False)
            
            # Review statistics
            stat_col1, stat_col2, stat_col3 = st.columns(3)
            
            with stat_col1:
                st.metric("Average Rating", f"{avg_rating:.1f} ⭐")
            with stat_col2:
                st.metric("Total Reviews", len(reviews))
            with stat_col3:
                five_star_percentage = (rating_counts.get(5, 0) / len(reviews)) * 100
                st.metric("5-Star Reviews", f"{five_star_percentage:.1f}%")
            
            # Rating distribution
            st.subheader("📊 Rating Distribution")
            
            rating_data = []
            for rating_val in [5, 4, 3, 2, 1]:
                count = rating_counts.get(rating_val, 0)
                percentage = (count / len(reviews)) * 100 if len(reviews) > 0 else 0
                rating_data.append({
                    'Rating': f"{rating_val} ⭐",
                    'Count': count,
                    'Percentage': f"{percentage:.1f}%"
                })
            
            rating_df = pd.DataFrame(rating_data)
            st.dataframe(rating_df, use_container_width=True, hide_index=True)
            
            # Display reviews
            st.subheader("📝 Recent Reviews")
            
            # Sort by date (most recent first)
            reviews_sorted = reviews.sort_values('date', ascending=False)
            
            for idx, (_, review) in enumerate(reviews_sorted.head(10).iterrows()):
                with st.container():
                    review_col1, review_col2 = st.columns([3, 1])
                    
                    with review_col1:
                        st.markdown(f"**{'⭐' * review['rating']} - {review['patient_name']}**")
                        st.write(f'"{review["review_text"]}"')
                        st.caption(f"Service: {review['service_type']} | Date: {review['date']}")
                    
                    with review_col2:
                        if review.get('verified', False):
                            st.success("✅ Verified")
                        days_ago = (datetime.now() - datetime.strptime(review['date'], '%Y-%m-%d')).days
                        st.caption(f"{days_ago} days ago")
                    
                    st.markdown("---")
        else:
            st.info("No reviews available for the selected service.")

# ============================================================================
# FOOTER
# ============================================================================

st.sidebar.markdown("---")
st.sidebar.markdown("### 🏥 Hospital Information")
st.sidebar.markdown("**Address:** No. 123, Hospital Road, Colombo 03")
st.sidebar.markdown("**Phone:** +94-11-2345678")
st.sidebar.markdown("**Email:** info@hospital.lk")
st.sidebar.markdown("**Emergency:** 1990")

st.sidebar.markdown("---")
st.sidebar.markdown("### 🕐 Operating Hours")
st.sidebar.markdown("**OPD:** 8:00 AM - 5:00 PM")
st.sidebar.markdown("**Lab:** 7:00 AM - 4:00 PM") 
st.sidebar.markdown("**Emergency:** 24/7")

st.sidebar.markdown("---")
st.sidebar.markdown("Made with ❤️ for better healthcare")
st.sidebar.markdown("© 2025 Hospital Admission Assistant")