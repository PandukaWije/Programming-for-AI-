"""
Sri Lanka Tourism Assistant - Streamlit UI
Interactive web interface for the tourism system
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import random
import warnings
import re
warnings.filterwarnings('ignore')

# Import the complete backend system
try:
    from backend import (SriLankaTourismAssistant, DataGenerator, 
                        RestaurantReservation, HotelReservation, AttractionReservation,
                        ReservationManager)
except ImportError:
    # If import fails, we'll use the simplified version below
    pass

# Simplified reservation system for basic functionality
import json
import os
from uuid import uuid4

class SimpleReservationManager:
    """Simplified reservation manager with basic file handling"""
    
    def __init__(self):
        self.reservations_file = "reservations.json"
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create reservations file if it doesn't exist"""
        if not os.path.exists(self.reservations_file):
            with open(self.reservations_file, 'w') as f:
                json.dump([], f)
    
    def make_reservation(self, reservation_data):
        """Add a new reservation"""
        try:
            # Load existing reservations
            with open(self.reservations_file, 'r') as f:
                reservations = json.load(f)
            
            # Add reservation ID and timestamp
            reservation_data['id'] = str(uuid4())[:8].upper()
            reservation_data['timestamp'] = datetime.now().isoformat()
            reservation_data['status'] = 'Confirmed'
            
            # Add to list
            reservations.append(reservation_data)
            
            # Save back
            with open(self.reservations_file, 'w') as f:
                json.dump(reservations, f, indent=2, default=str)
            
            return {'success': True, 'id': reservation_data['id']}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_reservations_by_email(self, email):
        """Get reservations for a specific email"""
        try:
            with open(self.reservations_file, 'r') as f:
                reservations = json.load(f)
            return [r for r in reservations if r.get('email') == email]
        except:
            return []
    
    def cancel_reservation(self, reservation_id):
        """Cancel a reservation"""
        try:
            with open(self.reservations_file, 'r') as f:
                reservations = json.load(f)
            
            for r in reservations:
                if r.get('id') == reservation_id:
                    r['status'] = 'Cancelled'
                    break
            
            with open(self.reservations_file, 'w') as f:
                json.dump(reservations, f, indent=2, default=str)
            
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}

# ============================================================================
# VALIDATION FUNCTIONS - REGEX PATTERNS
# ============================================================================

def validate_email(email):
    """Validate email using regex pattern"""
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(email_pattern, email) is not None

def validate_phone(phone):
    """Validate Sri Lankan phone numbers using regex"""
    # Sri Lankan phone patterns:
    # +94-XX-XXXXXXX or +94XXXXXXXXX
    # 0XX-XXXXXXX or 0XXXXXXXXX
    # XX-XXXXXXX or XXXXXXXXX
    phone_patterns = [
        r'^\+94-?[0-9]{2}-?[0-9]{7}$',  # +94-XX-XXXXXXX or +94XXXXXXXXX
        r'^0[0-9]{2}-?[0-9]{7}$',       # 0XX-XXXXXXX or 0XXXXXXXXX
        r'^[0-9]{2}-?[0-9]{7}$',        # XX-XXXXXXX or XXXXXXXXX
        r'^\+94[0-9]{9}$',              # +94XXXXXXXXX
        r'^0[0-9]{9}$'                  # 0XXXXXXXXX
    ]
    
    return any(re.match(pattern, phone.replace(' ', '')) for pattern in phone_patterns)

def validate_name(name):
    """Validate name using regex - only letters, spaces, and common punctuation"""
    name_pattern = r'^[a-zA-Z\s\.\'\-]{2,50}$'
    return re.match(name_pattern, name) is not None

def show_validation_error(field_name, message):
    """Show validation error message"""
    st.error(f"❌ {field_name}: {message}")

# ============================================================================
# BACKEND CLASSES (Simplified version - use the full backend in production)
# ============================================================================

class DataGenerator:
    """Generates synthetic tourism data for Sri Lankan destinations"""
    
    LOCATIONS = ['Kandy', 'Galle', 'Nuwara Eliya', 'Sigiriya', 'Colombo', 'Ella', 'Mirissa']
    
    RESTAURANTS = {
        'Kandy': ['White House Restaurant', 'Empire Cafe', 'Balaji Dosai', 'Helga\'s Folly'],
        'Galle': ['Pedlar\'s Inn Cafe', 'The Fort Printers', 'Mama\'s Galle Fort', 'Poonie\'s Kitchen'],
        'Nuwara Eliya': ['Grand Hotel', 'De Silva Food Center', 'Milano Restaurant', 'Kings Prawn'],
        'Sigiriya': ['Gamagedara Village Food', 'Sigiri Restaurant', 'Pradeep Restaurant'],
        'Colombo': ['Ministry of Crab', 'Curry Leaf', 'Nihonbashi', 'The Lagoon'],
        'Ella': ['Chill Cafe', 'Ella Flower Garden', 'Cafe Chill', 'Dream Cafe'],
        'Mirissa': ['Dewmini Roti Shop', 'Zephyr Restaurant', 'Sunset Restaurant', 'Happy Banana']
    }
    
    HOTELS = {
        'Kandy': ['Cinnamon Citadel', 'Earl\'s Regency', 'Mahaweli Reach', 'OZO Kandy'],
        'Galle': ['Amangalla', 'Fort Bazaar', 'Tamarind Hill', 'Jetwing Lighthouse'],
        'Nuwara Eliya': ['Grand Hotel', 'Jetwing St. Andrew\'s', 'The Hill Club', 'Araliya Green Hills'],
        'Sigiriya': ['Sigiriya Village', 'Hotel Sigiriya', 'Aliya Resort', 'Jetwing Lake'],
        'Colombo': ['Shangri-La', 'Galle Face Hotel', 'Cinnamon Grand', 'Hilton Colombo'],
        'Ella': ['98 Acres Resort', 'Ella Jungle Resort', 'Zion View', 'Oak Ray Ella Gap'],
        'Mirissa': ['Paradise Beach Club', 'Mandara Resort', 'Villa Araliya', 'Sri Sharavi']
    }
    
    ATTRACTIONS = {
        'Kandy': ['Temple of the Tooth', 'Royal Botanical Gardens', 'Kandy Lake', 'Bahiravokanda Temple'],
        'Galle': ['Galle Fort', 'Dutch Reformed Church', 'Maritime Museum', 'Japanese Peace Pagoda'],
        'Nuwara Eliya': ['Horton Plains', 'Gregory Lake', 'Victoria Park', 'Pedro Tea Estate'],
        'Sigiriya': ['Sigiriya Rock Fortress', 'Pidurangala Rock', 'Dambulla Cave Temple', 'Minneriya Safari'],
        'Colombo': ['Gangaramaya Temple', 'Galle Face Green', 'National Museum', 'Viharamahadevi Park'],
        'Ella': ['Nine Arch Bridge', 'Little Adam\'s Peak', 'Ravana Falls', 'Ella Rock'],
        'Mirissa': ['Whale Watching', 'Mirissa Beach', 'Coconut Tree Hill', 'Secret Beach']
    }
    
    @classmethod
    def generate_restaurants(cls):
        data = []
        for location in cls.LOCATIONS:
            restaurants = cls.RESTAURANTS.get(location, [])
            for rest in restaurants:
                data.append({
                    'id': f"R{len(data)+1:03d}",
                    'name': rest,
                    'location': location,
                    'cuisine': random.choice(['Sri Lankan', 'Indian', 'Chinese', 'Continental', 'Seafood', 'Italian', 'Cafe']),
                    'rating': round(random.uniform(3.5, 5.0), 1),
                    'price_range': random.choice(['₨', '₨₨', '₨₨₨', '₨₨₨₨']),
                    'avg_cost_per_person': random.randint(500, 5000),
                    'reviews_count': random.randint(50, 1000)
                })
        return pd.DataFrame(data)
    
    @classmethod
    def generate_hotels(cls):
        data = []
        facilities_list = ['WiFi', 'Pool', 'Spa', 'Restaurant', 'Bar', 'Gym', 'Parking', 'AC']
        for location in cls.LOCATIONS:
            hotels = cls.HOTELS.get(location, [])
            for hotel in hotels:
                facilities = random.sample(facilities_list, random.randint(4, 7))
                data.append({
                    'id': f"H{len(data)+1:03d}",
                    'name': hotel,
                    'location': location,
                    'type': random.choice(['Luxury', 'Boutique', 'Resort', 'Budget', 'Heritage']),
                    'star_rating': random.choice([3, 4, 5]),
                    'rating': round(random.uniform(3.5, 5.0), 1),
                    'price_per_night': random.randint(3000, 50000),
                    'facilities': ', '.join(facilities),
                    'rooms_available': random.randint(10, 100)
                })
        return pd.DataFrame(data)
    
    @classmethod
    def generate_attractions(cls):
        data = []
        for location in cls.LOCATIONS:
            attractions = cls.ATTRACTIONS.get(location, [])
            for attr in attractions:
                data.append({
                    'id': f"A{len(data)+1:03d}",
                    'name': attr,
                    'location': location,
                    'category': random.choice(['Historical', 'Natural', 'Religious', 'Adventure', 'Cultural']),
                    'rating': round(random.uniform(3.5, 5.0), 1),
                    'entry_fee': random.choice([0, 500, 1000, 1500, 2000, 3000]),
                    'visit_duration_hours': random.choice([1, 2, 3, 4, 6, 8]),
                    'best_time': random.choice(['Morning', 'Afternoon', 'Evening', 'All Day'])
                })
        return pd.DataFrame(data)
    
    @classmethod
    def generate_emergency_services(cls):
        data = []
        services = ['Hospital', 'Police Station', 'Tourist Police']
        for location in cls.LOCATIONS:
            for service in services:
                data.append({
                    'id': f"E{len(data)+1:03d}",
                    'name': f"{location} {service}",
                    'location': location,
                    'service_type': service,
                    'contact': f"+94-{random.randint(70, 77)}-{random.randint(1000000, 9999999)}",
                    'emergency_number': '1990' if service == 'Police Station' else '110'
                })
        return pd.DataFrame(data)

# ============================================================================
# STREAMLIT APP CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="Sri Lanka Tourism Assistant",
    page_icon="🇱🇰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #424242;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1E88E5;
    }
    .location-card {
        background-color: #ffffff;
        padding: 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1E88E5;
        color: white;
    }
    .rating-star {
        color: #FFC107;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# DATA LOADING & CACHING
# ============================================================================

@st.cache_data
def load_data():
    """Load all tourism data with caching"""
    data = {
        'restaurants': DataGenerator.generate_restaurants(),
        'hotels': DataGenerator.generate_hotels(),
        'attractions': DataGenerator.generate_attractions(),
        'emergency': DataGenerator.generate_emergency_services()
    }
    return data

# Load data
data = load_data()

# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================

st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/thumb/1/11/Flag_of_Sri_Lanka.svg/1200px-Flag_of_Sri_Lanka.svg.png", width=100)
st.sidebar.title("🇱🇰 Navigation")

page = st.sidebar.radio(
    "Select Page",
    ["🏠 Home", "📍 Explore Locations", "🔍 Search & Filter", 
     "💡 Recommendations", "📝 Make Reservation", "🎫 My Bookings",
     "💰 Budget Planner", "📊 Analytics", 
     "🚨 Emergency Services", "ℹ️ About"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 Quick Stats")
st.sidebar.metric("Total Locations", len(DataGenerator.LOCATIONS))
st.sidebar.metric("Restaurants", len(data['restaurants']))
st.sidebar.metric("Hotels", len(data['hotels']))
st.sidebar.metric("Attractions", len(data['attractions']))

# Debug info
st.sidebar.markdown("---")
st.sidebar.markdown("### 🔧 Debug Info")
st.sidebar.write(f"Selected: {page}")

# Debug: Show current page
st.sidebar.write(f"Current page: {page}")

# ============================================================================
# PAGE: HOME / DASHBOARD
# ============================================================================

if page == "🏠 Home":
    st.markdown("<div class='main-header'>🇱🇰 Sri Lanka Tourism Assistant</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub-header'>Your Complete Guide to Exploring Sri Lanka</div>", unsafe_allow_html=True)
    
    # Hero section
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("🍽️ **27+ Restaurants**\nDiscover authentic Sri Lankan cuisine and international dining")
    
    with col2:
        st.success("🏨 **28+ Hotels**\nFrom luxury resorts to budget-friendly stays")
    
    with col3:
        st.warning("🎯 **28+ Attractions**\nExplore historical sites, natural wonders, and cultural landmarks")
    
    st.markdown("---")
    
    # Featured locations
    st.header("📍 Featured Destinations")
    
    cols = st.columns(4)
    featured = ['Kandy', 'Ella', 'Sigiriya', 'Galle']
    
    for idx, location in enumerate(featured):
        with cols[idx]:
            # Get location stats
            loc_rest = data['restaurants'][data['restaurants']['location'] == location]
            loc_hotels = data['hotels'][data['hotels']['location'] == location]
            loc_attr = data['attractions'][data['attractions']['location'] == location]
            
            avg_rating = round(loc_rest['rating'].mean(), 1) if len(loc_rest) > 0 else 0
            
            st.markdown(f"""
            <div class='location-card'>
                <h3>{location}</h3>
                <p>⭐ {avg_rating} Average Rating</p>
                <p>🍽️ {len(loc_rest)} Restaurants</p>
                <p>🏨 {len(loc_hotels)} Hotels</p>
                <p>🎯 {len(loc_attr)} Attractions</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Top rated across all locations
    st.header("🏆 Top Rated in Sri Lanka")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("🍽️ Best Restaurants")
        top_rest = data['restaurants'].nlargest(5, 'rating')[['name', 'location', 'rating', 'cuisine']]
        for _, row in top_rest.iterrows():
            st.markdown(f"**{row['name']}** ({row['location']})")
            st.markdown(f"⭐ {row['rating']} • {row['cuisine']}")
            st.markdown("---")
    
    with col2:
        st.subheader("🏨 Best Hotels")
        top_hotels = data['hotels'].nlargest(5, 'rating')[['name', 'location', 'rating', 'type']]
        for _, row in top_hotels.iterrows():
            st.markdown(f"**{row['name']}** ({row['location']})")
            st.markdown(f"⭐ {row['rating']} • {row['type']}")
            st.markdown("---")
    
    with col3:
        st.subheader("🎯 Best Attractions")
        top_attr = data['attractions'].nlargest(5, 'rating')[['name', 'location', 'rating', 'category']]
        for _, row in top_attr.iterrows():
            st.markdown(f"**{row['name']}** ({row['location']})")
            st.markdown(f"⭐ {row['rating']} • {row['category']}")
            st.markdown("---")

# ============================================================================
# PAGE: EXPLORE LOCATIONS
# ============================================================================

elif page == "📍 Explore Locations":
    st.title("📍 Explore Destinations")
    
    # Location selector
    selected_location = st.selectbox(
        "Select a Location",
        DataGenerator.LOCATIONS,
        index=0
    )
    
    # Get location data
    loc_rest = data['restaurants'][data['restaurants']['location'] == selected_location]
    loc_hotels = data['hotels'][data['hotels']['location'] == selected_location]
    loc_attr = data['attractions'][data['attractions']['location'] == selected_location]
    
    # Location overview
    st.header(f"🌟 {selected_location} Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Restaurants", len(loc_rest))
    with col2:
        st.metric("Hotels", len(loc_hotels))
    with col3:
        st.metric("Attractions", len(loc_attr))
    with col4:
        avg_rating = round((loc_rest['rating'].mean() + loc_hotels['rating'].mean() + loc_attr['rating'].mean()) / 3, 2)
        st.metric("Avg Rating", f"⭐ {avg_rating}")
    
    st.markdown("---")
    
    # Tabs for different categories
    tab1, tab2, tab3 = st.tabs(["🍽️ Restaurants", "🏨 Hotels", "🎯 Attractions"])
    
    with tab1:
        st.subheader(f"Restaurants in {selected_location}")
        
        if len(loc_rest) > 0:
            # Filters
            col1, col2 = st.columns(2)
            with col1:
                cuisine_filter = st.multiselect("Filter by Cuisine", loc_rest['cuisine'].unique())
            with col2:
                min_rating = st.slider("Minimum Rating", 0.0, 5.0, 0.0, 0.5)
            
            # Apply filters
            filtered_rest = loc_rest.copy()
            if cuisine_filter:
                filtered_rest = filtered_rest[filtered_rest['cuisine'].isin(cuisine_filter)]
            filtered_rest = filtered_rest[filtered_rest['rating'] >= min_rating]
            
            # Sort options
            sort_by = st.selectbox("Sort by", ["Rating (High to Low)", "Price (Low to High)", "Price (High to Low)"])
            
            if sort_by == "Rating (High to Low)":
                filtered_rest = filtered_rest.sort_values('rating', ascending=False)
            elif sort_by == "Price (Low to High)":
                filtered_rest = filtered_rest.sort_values('avg_cost_per_person', ascending=True)
            else:
                filtered_rest = filtered_rest.sort_values('avg_cost_per_person', ascending=False)
            
            # Display results
            for _, row in filtered_rest.iterrows():
                with st.expander(f"⭐ {row['rating']} - {row['name']}"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**Cuisine:** {row['cuisine']}")
                        st.write(f"**Rating:** ⭐ {row['rating']} ({row['reviews_count']} reviews)")
                    with col2:
                        st.write(f"**Price Range:** {row['price_range']}")
                        st.write(f"**Avg Cost:** LKR {row['avg_cost_per_person']}")
        else:
            st.info("No restaurants available for this location")
    
    with tab2:
        st.subheader(f"Hotels in {selected_location}")
        
        if len(loc_hotels) > 0:
            # Filters
            col1, col2 = st.columns(2)
            with col1:
                type_filter = st.multiselect("Filter by Type", loc_hotels['type'].unique())
            with col2:
                star_filter = st.multiselect("Filter by Stars", sorted(loc_hotels['star_rating'].unique()))
            
            # Apply filters
            filtered_hotels = loc_hotels.copy()
            if type_filter:
                filtered_hotels = filtered_hotels[filtered_hotels['type'].isin(type_filter)]
            if star_filter:
                filtered_hotels = filtered_hotels[filtered_hotels['star_rating'].isin(star_filter)]
            
            # Sort
            sort_by = st.selectbox("Sort by", ["Rating (High to Low)", "Price (Low to High)", "Price (High to Low)"], key="hotel_sort")
            
            if sort_by == "Rating (High to Low)":
                filtered_hotels = filtered_hotels.sort_values('rating', ascending=False)
            elif sort_by == "Price (Low to High)":
                filtered_hotels = filtered_hotels.sort_values('price_per_night', ascending=True)
            else:
                filtered_hotels = filtered_hotels.sort_values('price_per_night', ascending=False)
            
            # Display results
            for _, row in filtered_hotels.iterrows():
                with st.expander(f"⭐ {row['rating']} - {row['name']} ({'⭐' * row['star_rating']})"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**Type:** {row['type']}")
                        st.write(f"**Rating:** ⭐ {row['rating']}")
                        st.write(f"**Facilities:** {row['facilities']}")
                    with col2:
                        st.write(f"**Stars:** {'⭐' * row['star_rating']}")
                        st.write(f"**Price/Night:** LKR {row['price_per_night']}")
                        st.write(f"**Rooms Available:** {row['rooms_available']}")
        else:
            st.info("No hotels available for this location")
    
    with tab3:
        st.subheader(f"Attractions in {selected_location}")
        
        if len(loc_attr) > 0:
            # Filters
            col1, col2 = st.columns(2)
            with col1:
                category_filter = st.multiselect("Filter by Category", loc_attr['category'].unique())
            with col2:
                free_only = st.checkbox("Free Entry Only")
            
            # Apply filters
            filtered_attr = loc_attr.copy()
            if category_filter:
                filtered_attr = filtered_attr[filtered_attr['category'].isin(category_filter)]
            if free_only:
                filtered_attr = filtered_attr[filtered_attr['entry_fee'] == 0]
            
            # Sort
            filtered_attr = filtered_attr.sort_values('rating', ascending=False)
            
            # Display results
            for _, row in filtered_attr.iterrows():
                with st.expander(f"⭐ {row['rating']} - {row['name']}"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**Category:** {row['category']}")
                        st.write(f"**Rating:** ⭐ {row['rating']}")
                        st.write(f"**Best Time to Visit:** {row['best_time']}")
                    with col2:
                        entry = "Free" if row['entry_fee'] == 0 else f"LKR {row['entry_fee']}"
                        st.write(f"**Entry Fee:** {entry}")
                        st.write(f"**Visit Duration:** {row['visit_duration_hours']} hours")
        else:
            st.info("No attractions available for this location")

# ============================================================================
# PAGE: SEARCH & FILTER
# ============================================================================

elif page == "🔍 Search & Filter":
    st.title("🔍 Search & Filter")
    
    # Select entity type
    entity_type = st.selectbox("Search in", ["Restaurants", "Hotels", "Attractions"])
    
    # Search box
    search_term = st.text_input("🔎 Search by name", "")
    
    col1, col2 = st.columns(2)
    
    with col1:
        location_filter = st.multiselect("Filter by Location", ["All"] + DataGenerator.LOCATIONS)
    
    with col2:
        min_rating_search = st.slider("Minimum Rating", 0.0, 5.0, 3.5, 0.1)
    
    # Get data based on entity type
    if entity_type == "Restaurants":
        df = data['restaurants'].copy()
        price_col = 'avg_cost_per_person'
        
        # Additional filters
        col1, col2 = st.columns(2)
        with col1:
            max_price = st.number_input("Max Price per Person (LKR)", min_value=0, max_value=10000, value=5000, step=500)
        with col2:
            cuisine_search = st.multiselect("Cuisine", df['cuisine'].unique())
        
    elif entity_type == "Hotels":
        df = data['hotels'].copy()
        price_col = 'price_per_night'
        
        # Additional filters
        col1, col2 = st.columns(2)
        with col1:
            max_price = st.number_input("Max Price per Night (LKR)", min_value=0, max_value=100000, value=50000, step=5000)
        with col2:
            hotel_type = st.multiselect("Hotel Type", df['type'].unique())
        
        facility_search = st.multiselect("Required Facilities", 
                                        ['WiFi', 'Pool', 'Spa', 'Restaurant', 'Bar', 'Gym', 'Parking', 'AC'])
    
    else:  # Attractions
        df = data['attractions'].copy()
        
        # Additional filters
        col1, col2 = st.columns(2)
        with col1:
            max_fee = st.number_input("Max Entry Fee (LKR)", min_value=0, max_value=5000, value=3000, step=500)
        with col2:
            attr_category = st.multiselect("Category", df['category'].unique())
    
    # Apply filters
    filtered_df = df.copy()
    
    # Search term
    if search_term:
        filtered_df = filtered_df[filtered_df['name'].str.contains(search_term, case=False, na=False)]
    
    # Location
    if location_filter and "All" not in location_filter:
        filtered_df = filtered_df[filtered_df['location'].isin(location_filter)]
    
    # Rating
    filtered_df = filtered_df[filtered_df['rating'] >= min_rating_search]
    
    # Entity-specific filters
    if entity_type == "Restaurants":
        filtered_df = filtered_df[filtered_df[price_col] <= max_price]
        if cuisine_search:
            filtered_df = filtered_df[filtered_df['cuisine'].isin(cuisine_search)]
    
    elif entity_type == "Hotels":
        filtered_df = filtered_df[filtered_df[price_col] <= max_price]
        if hotel_type:
            filtered_df = filtered_df[filtered_df['type'].isin(hotel_type)]
        if facility_search:
            def has_facilities(fac_str):
                return all(f in fac_str for f in facility_search)
            filtered_df = filtered_df[filtered_df['facilities'].apply(has_facilities)]
    
    else:  # Attractions
        filtered_df = filtered_df[filtered_df['entry_fee'] <= max_fee]
        if attr_category:
            filtered_df = filtered_df[filtered_df['category'].isin(attr_category)]
    
    # Display results
    st.markdown("---")
    st.subheader(f"📊 Results: {len(filtered_df)} {entity_type} Found")
    
    if len(filtered_df) > 0:
        # Display as dataframe
        st.dataframe(filtered_df, use_container_width=True, height=400)
        
        # Download option
        csv = filtered_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Results as CSV",
            data=csv,
            file_name=f"{entity_type.lower()}_results.csv",
            mime="text/csv"
        )
    else:
        st.warning("No results found matching your criteria. Try adjusting the filters.")

# ============================================================================
# PAGE: RECOMMENDATIONS
# ============================================================================

elif page == "💡 Recommendations":
    st.title("💡 Smart Recommendations")
    
    st.markdown("Get personalized recommendations based on your preferences!")
    
    # User preferences
    st.header("📝 Your Preferences")
    
    col1, col2 = st.columns(2)
    
    with col1:
        pref_location = st.selectbox("Preferred Location", ["Any"] + DataGenerator.LOCATIONS)
        budget = st.number_input("Budget per Person/Night (LKR)", min_value=1000, max_value=100000, value=10000, step=1000)
    
    with col2:
        min_rating_pref = st.slider("Minimum Acceptable Rating", 0.0, 5.0, 4.0, 0.5)
        top_n = st.slider("Number of Recommendations", 3, 10, 5)
    
    st.markdown("---")
    
    # Recommendation tabs
    tab1, tab2, tab3 = st.tabs(["🍽️ Restaurants", "🏨 Hotels", "🎯 Attractions"])
    
    with tab1:
        st.subheader("Recommended Restaurants")
        
        # Filter restaurants
        rest_df = data['restaurants'].copy()
        if pref_location != "Any":
            rest_df = rest_df[rest_df['location'] == pref_location]
        
        rest_df = rest_df[rest_df['rating'] >= min_rating_pref]
        rest_df = rest_df[rest_df['avg_cost_per_person'] <= budget]
        
        if len(rest_df) > 0:
            # Sort by rating and get top N
            recommended = rest_df.nlargest(top_n, 'rating')
            
            for idx, (_, row) in enumerate(recommended.iterrows(), 1):
                with st.container():
                    st.markdown(f"### {idx}. {row['name']}")
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Rating", f"⭐ {row['rating']}")
                    with col2:
                        st.metric("Location", row['location'])
                    with col3:
                        st.metric("Cost", f"LKR {row['avg_cost_per_person']}")
                    
                    st.write(f"**Cuisine:** {row['cuisine']} | **Price Range:** {row['price_range']}")
                    st.markdown("---")
        else:
            st.info("No restaurants match your criteria. Try adjusting your preferences.")
    
    with tab2:
        st.subheader("Recommended Hotels")
        
        # Filter hotels
        hotel_df = data['hotels'].copy()
        if pref_location != "Any":
            hotel_df = hotel_df[hotel_df['location'] == pref_location]
        
        hotel_df = hotel_df[hotel_df['rating'] >= min_rating_pref]
        hotel_df = hotel_df[hotel_df['price_per_night'] <= budget]
        
        if len(hotel_df) > 0:
            # Sort by rating and get top N
            recommended = hotel_df.nlargest(top_n, 'rating')
            
            for idx, (_, row) in enumerate(recommended.iterrows(), 1):
                with st.container():
                    st.markdown(f"### {idx}. {row['name']}")
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Rating", f"⭐ {row['rating']}")
                    with col2:
                        st.metric("Stars", f"{'⭐' * row['star_rating']}")
                    with col3:
                        st.metric("Location", row['location'])
                    with col4:
                        st.metric("Price/Night", f"LKR {row['price_per_night']}")
                    
                    st.write(f"**Type:** {row['type']} | **Facilities:** {row['facilities']}")
                    st.markdown("---")
        else:
            st.info("No hotels match your criteria. Try adjusting your preferences.")
    
    with tab3:
        st.subheader("Recommended Attractions")
        
        # Filter attractions
        attr_df = data['attractions'].copy()
        if pref_location != "Any":
            attr_df = attr_df[attr_df['location'] == pref_location]
        
        attr_df = attr_df[attr_df['rating'] >= min_rating_pref]
        
        if len(attr_df) > 0:
            # Sort by rating and get top N
            recommended = attr_df.nlargest(top_n, 'rating')
            
            for idx, (_, row) in enumerate(recommended.iterrows(), 1):
                with st.container():
                    st.markdown(f"### {idx}. {row['name']}")
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Rating", f"⭐ {row['rating']}")
                    with col2:
                        st.metric("Category", row['category'])
                    with col3:
                        entry = "Free" if row['entry_fee'] == 0 else f"LKR {row['entry_fee']}"
                        st.metric("Entry Fee", entry)
                    with col4:
                        st.metric("Duration", f"{row['visit_duration_hours']}h")
                    
                    st.write(f"**Location:** {row['location']} | **Best Time:** {row['best_time']}")
                    st.markdown("---")
        else:
            st.info("No attractions match your criteria. Try adjusting your preferences.")

# ============================================================================
# PAGE: MAKE RESERVATION
# ============================================================================

elif page == "📝 Make Reservation":
    st.title("📝 Make a Reservation")
    
    st.markdown("Book your perfect Sri Lankan experience!")
    
    # Show current data status
    st.info(f"📊 System Status: {len(data['restaurants'])} restaurants, {len(data['hotels'])} hotels, {len(data['attractions'])} attractions loaded")
    
    # Show sample data
    with st.expander("📋 Sample Available Options", expanded=False):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.write("**Sample Restaurants:**")
            sample_rest = data['restaurants'].head(3)
            for _, row in sample_rest.iterrows():
                st.write(f"• {row['name']} ({row['location']})")
        with col2:
            st.write("**Sample Hotels:**")
            sample_hotels = data['hotels'].head(3)
            for _, row in sample_hotels.iterrows():
                st.write(f"• {row['name']} ({row['location']})")
        with col3:
            st.write("**Sample Attractions:**")
            sample_attr = data['attractions'].head(3)
            for _, row in sample_attr.iterrows():
                st.write(f"• {row['name']} ({row['location']})")
    
    # Initialize reservation manager
    try:
        if 'reservation_manager' not in st.session_state:
            st.session_state.reservation_manager = SimpleReservationManager()
        st.success("✅ Reservation system initialized")
    except Exception as e:
        st.error(f"❌ Error initializing reservation system: {e}")
        st.stop()
    
    # Reservation type selector
    reservation_type = st.selectbox(
        "What would you like to book?",
        ["🍽️ Restaurant", "🏨 Hotel", "🎯 Attraction"]
    )
    
    # Customer information section
    st.header("👤 Customer Information")
    col1, col2 = st.columns(2)
    
    with col1:
        customer_name = st.text_input("Full Name*", placeholder="Enter your full name")
        customer_email = st.text_input("Email Address*", placeholder="your.email@example.com")
    
    with col2:
        customer_phone = st.text_input("Phone Number*", placeholder="+94-XXX-XXXXXXX or 0XX-XXXXXXX")
        number_of_people = st.number_input("Number of People*", min_value=1, max_value=20, value=2)
    
    # Real-time validation feedback
    validation_errors = []
    
    if customer_name and not validate_name(customer_name):
        show_validation_error("Full Name", "Please enter a valid name (only letters, spaces, dots, apostrophes, and hyphens allowed)")
        validation_errors.append("name")
    
    if customer_email and not validate_email(customer_email):
        show_validation_error("Email", "Please enter a valid email address (example: user@domain.com)")
        validation_errors.append("email")
    
    if customer_phone and not validate_phone(customer_phone):
        show_validation_error("Phone Number", "Please enter a valid Sri Lankan phone number (+94-XX-XXXXXXX, 0XX-XXXXXXX, or similar format)")
        validation_errors.append("phone")
    
    # Entity selection based on type
    st.markdown("---")
    
    if reservation_type == "🍽️ Restaurant":
        st.header("🍽️ Restaurant Reservation")
        
        # Location and restaurant selection
        col1, col2 = st.columns(2)
        with col1:
            selected_location = st.selectbox("Select Location", DataGenerator.LOCATIONS)
        with col2:
            # Filter restaurants by location
            location_restaurants = data['restaurants'][data['restaurants']['location'] == selected_location]
            
            if len(location_restaurants) > 0:
                # Create formatted restaurant options
                restaurant_options = []
                for _, row in location_restaurants.iterrows():
                    restaurant_options.append(f"{row['name']} - {row['cuisine']} (⭐{row['rating']}) - LKR {row['avg_cost_per_person']}/person")
                
                selected_restaurant_display = st.selectbox("Select Restaurant", restaurant_options)
                # Extract restaurant name from the display string
                selected_restaurant_name = selected_restaurant_display.split(" - ")[0]
                restaurant_info = location_restaurants[location_restaurants['name'] == selected_restaurant_name].iloc[0]
            else:
                st.error("No restaurants found in this location")
                restaurant_info = None
        
        if restaurant_info is not None:
            # Reservation details
            col1, col2 = st.columns(2)
            with col1:
                reservation_date = st.date_input("Reservation Date*", 
                                               min_value=datetime.now().date(),
                                               value=datetime.now().date())
            with col2:
                reservation_time = st.time_input("Preferred Time*", value=datetime.strptime("19:00", "%H:%M").time())
            
            special_requests = st.text_area("Special Requests", 
                                          placeholder="Any dietary restrictions, special occasions, etc.")
            
            # Show restaurant details
            st.subheader("📋 Restaurant Details")
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Name:** {restaurant_info['name']}")
                st.write(f"**Cuisine:** {restaurant_info['cuisine']}")
                st.write(f"**Rating:** ⭐ {restaurant_info['rating']}")
            with col2:
                st.write(f"**Location:** {restaurant_info['location']}")
                st.write(f"**Price Range:** {restaurant_info['price_range']}")
                st.write(f"**Avg Cost:** LKR {restaurant_info['avg_cost_per_person']}/person")
            
            # Estimated cost
            estimated_cost = restaurant_info['avg_cost_per_person'] * number_of_people
            st.info(f"💰 **Estimated Total Cost:** LKR {estimated_cost:,}")
            
            # Make reservation button
            if st.button("🎉 Confirm Reservation", type="primary"):
                # Validate all required fields and formats
                if not customer_name or not customer_email or not customer_phone:
                    st.warning("Please fill in all required fields (marked with *)")
                elif validation_errors:
                    st.error("Please fix the validation errors above before proceeding.")
                elif not validate_name(customer_name):
                    show_validation_error("Full Name", "Invalid name format")
                elif not validate_email(customer_email):
                    show_validation_error("Email", "Invalid email format")
                elif not validate_phone(customer_phone):
                    show_validation_error("Phone Number", "Invalid phone number format")
                else:
                    reservation_data = {
                        'type': 'Restaurant',
                        'name': customer_name.strip(),
                        'email': customer_email.strip().lower(),
                        'phone': customer_phone.strip(),
                        'people': number_of_people,
                        'restaurant': restaurant_info['name'],
                        'location': selected_location,
                        'date': str(reservation_date),
                        'time': str(reservation_time),
                        'requests': special_requests.strip(),
                        'estimated_cost': estimated_cost
                    }
                    
                    result = st.session_state.reservation_manager.make_reservation(reservation_data)
                    
                    if result['success']:
                        st.success(f"✅ Reservation confirmed! Your booking ID is: {result['id']}")
                        st.info(f"📧 You can find your booking later using email: {customer_email.strip().lower()}")
                        st.balloons()
                        
                        # Show booking summary
                        with st.expander("📋 Booking Summary", expanded=True):
                            st.write(f"**Booking ID:** {result['id']}")
                            st.write(f"**Customer:** {customer_name.strip()}")
                            st.write(f"**Email:** {customer_email.strip().lower()}")
                            st.write(f"**Phone:** {customer_phone.strip()}")
                            st.write(f"**Restaurant:** {restaurant_info['name']}")
                            st.write(f"**Location:** {selected_location}")
                            st.write(f"**Date:** {reservation_date}")
                            st.write(f"**Time:** {reservation_time}")
                            st.write(f"**Party Size:** {number_of_people} people")
                            st.write(f"**Estimated Cost:** LKR {estimated_cost:,}")
                            if special_requests.strip():
                                st.write(f"**Special Requests:** {special_requests.strip()}")
                    else:
                        st.error(f"❌ Error making reservation: {result.get('error', 'Unknown error')}")
    
    elif reservation_type == "🏨 Hotel":
        st.header("🏨 Hotel Reservation")
        
        # Location and hotel selection
        col1, col2 = st.columns(2)
        with col1:
            selected_location = st.selectbox("Select Location", DataGenerator.LOCATIONS)
        with col2:
            # Filter hotels by location
            location_hotels = data['hotels'][data['hotels']['location'] == selected_location]
            
            if len(location_hotels) > 0:
                # Create formatted hotel options
                hotel_options = []
                for _, row in location_hotels.iterrows():
                    stars = '⭐' * row['star_rating']
                    hotel_options.append(f"{row['name']} - {row['type']} {stars} (⭐{row['rating']}) - LKR {row['price_per_night']}/night")
                
                selected_hotel_display = st.selectbox("Select Hotel", hotel_options)
                # Extract hotel name from the display string
                selected_hotel_name = selected_hotel_display.split(" - ")[0]
                hotel_info = location_hotels[location_hotels['name'] == selected_hotel_name].iloc[0]
            else:
                st.error("No hotels found in this location")
                hotel_info = None
        
        if hotel_info is not None:
            # Reservation details
            col1, col2 = st.columns(2)
            with col1:
                check_in_date = st.date_input("Check-in Date*", 
                                            min_value=datetime.now().date(),
                                            value=datetime.now().date())
            with col2:
                check_out_date = st.date_input("Check-out Date*", 
                                             min_value=datetime.now().date() + timedelta(days=1),
                                             value=datetime.now().date() + timedelta(days=2))
            
            col1, col2 = st.columns(2)
            with col1:
                room_type = st.selectbox("Room Type", ["Standard", "Deluxe", "Suite", "Family"])
            with col2:
                number_of_rooms = st.number_input("Number of Rooms*", min_value=1, max_value=10, value=1)
            
            special_requests = st.text_area("Special Requests", 
                                          placeholder="Room preferences, accessibility needs, etc.")
            
            # Show hotel details
            st.subheader("📋 Hotel Details")
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Name:** {hotel_info['name']}")
                st.write(f"**Type:** {hotel_info['type']}")
                st.write(f"**Rating:** ⭐ {hotel_info['rating']}")
                st.write(f"**Stars:** {'⭐' * hotel_info['star_rating']}")
            with col2:
                st.write(f"**Location:** {hotel_info['location']}")
                st.write(f"**Price/Night:** LKR {hotel_info['price_per_night']}")
                st.write(f"**Facilities:** {hotel_info['facilities']}")
            
            # Calculate cost
            if check_out_date > check_in_date:
                nights = (check_out_date - check_in_date).days
                total_cost = hotel_info['price_per_night'] * nights * number_of_rooms
                st.info(f"💰 **Total Cost:** LKR {total_cost:,} ({nights} nights × {number_of_rooms} rooms)")
                
                # Make reservation button
                if st.button("🎉 Confirm Reservation", type="primary", key="hotel_confirm"):
                    # Validate all required fields and formats
                    if not customer_name or not customer_email or not customer_phone:
                        st.warning("Please fill in all required fields (marked with *)")
                    elif validation_errors:
                        st.error("Please fix the validation errors above before proceeding.")
                    elif not validate_name(customer_name):
                        show_validation_error("Full Name", "Invalid name format")
                    elif not validate_email(customer_email):
                        show_validation_error("Email", "Invalid email format")
                    elif not validate_phone(customer_phone):
                        show_validation_error("Phone Number", "Invalid phone number format")
                    else:
                        reservation_data = {
                            'type': 'Hotel',
                            'name': customer_name.strip(),
                            'email': customer_email.strip().lower(),
                            'phone': customer_phone.strip(),
                            'people': number_of_people,
                            'hotel': hotel_info['name'],
                            'location': selected_location,
                            'check_in': str(check_in_date),
                            'check_out': str(check_out_date),
                            'nights': nights,
                            'room_type': room_type,
                            'rooms': number_of_rooms,
                            'requests': special_requests.strip(),
                            'total_cost': total_cost
                        }
                        
                        result = st.session_state.reservation_manager.make_reservation(reservation_data)
                        
                        if result['success']:
                            st.success(f"✅ Hotel reservation confirmed! Your booking ID is: {result['id']}")
                            st.info(f"📧 You can find your booking later using email: {customer_email.strip().lower()}")
                            st.balloons()
                            
                            # Show booking summary
                            with st.expander("📋 Booking Summary", expanded=True):
                                st.write(f"**Booking ID:** {result['id']}")
                                st.write(f"**Customer:** {customer_name.strip()}")
                                st.write(f"**Email:** {customer_email.strip().lower()}")
                                st.write(f"**Phone:** {customer_phone.strip()}")
                                st.write(f"**Hotel:** {hotel_info['name']}")
                                st.write(f"**Location:** {selected_location}")
                                st.write(f"**Check-in:** {check_in_date}")
                                st.write(f"**Check-out:** {check_out_date}")
                                st.write(f"**Nights:** {nights}")
                                st.write(f"**Guests:** {number_of_people} people")
                                st.write(f"**Rooms:** {number_of_rooms} × {room_type}")
                                st.write(f"**Total Cost:** LKR {total_cost:,}")
                                if special_requests.strip():
                                    st.write(f"**Special Requests:** {special_requests.strip()}")
                        else:
                            st.error(f"❌ Error making reservation: {result.get('error', 'Unknown error')}")
            else:
                st.error("Check-out date must be after check-in date")
    
    else:  # Attraction
        st.header("🎯 Attraction Booking")
        
        # Location and attraction selection
        col1, col2 = st.columns(2)
        with col1:
            selected_location = st.selectbox("Select Location", DataGenerator.LOCATIONS)
        with col2:
            # Filter attractions by location
            location_attractions = data['attractions'][data['attractions']['location'] == selected_location]
            
            if len(location_attractions) > 0:
                # Create formatted attraction options
                attraction_options = []
                for _, row in location_attractions.iterrows():
                    fee_text = "Free" if row['entry_fee'] == 0 else f"LKR {row['entry_fee']}"
                    attraction_options.append(f"{row['name']} - {row['category']} (⭐{row['rating']}) - {fee_text}")
                
                selected_attraction_display = st.selectbox("Select Attraction", attraction_options)
                # Extract attraction name from the display string
                selected_attraction_name = selected_attraction_display.split(" - ")[0]
                attraction_info = location_attractions[location_attractions['name'] == selected_attraction_name].iloc[0]
            else:
                st.error("No attractions found in this location")
                attraction_info = None
        
        if attraction_info is not None:
            # Reservation details
            col1, col2 = st.columns(2)
            with col1:
                visit_date = st.date_input("Visit Date*", 
                                         min_value=datetime.now().date(),
                                         value=datetime.now().date())
            with col2:
                visit_time = st.selectbox("Preferred Time", 
                                        ["9:00 AM", "11:00 AM", "1:00 PM", "3:00 PM", "5:00 PM"])
            
            special_requests = st.text_area("Special Requests", 
                                          placeholder="Accessibility needs, group requirements, etc.")
            
            # Show attraction details
            st.subheader("📋 Attraction Details")
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Name:** {attraction_info['name']}")
                st.write(f"**Category:** {attraction_info['category']}")
                st.write(f"**Rating:** ⭐ {attraction_info['rating']}")
            with col2:
                st.write(f"**Location:** {attraction_info['location']}")
                entry_fee_text = "Free" if attraction_info['entry_fee'] == 0 else f"LKR {attraction_info['entry_fee']}"
                st.write(f"**Entry Fee:** {entry_fee_text}")
                st.write(f"**Duration:** {attraction_info['visit_duration_hours']} hours")
                st.write(f"**Best Time:** {attraction_info['best_time']}")
            
            # Calculate cost
            total_cost = attraction_info['entry_fee'] * number_of_people
            if total_cost == 0:
                st.info("🎉 **Free Entry!**")
            else:
                st.info(f"💰 **Total Cost:** LKR {total_cost:,}")
            
            # Make reservation button
            if st.button("🎉 Confirm Booking", type="primary", key="attraction_confirm"):
                # Validate all required fields and formats
                if not customer_name or not customer_email or not customer_phone:
                    st.warning("Please fill in all required fields (marked with *)")
                elif validation_errors:
                    st.error("Please fix the validation errors above before proceeding.")
                elif not validate_name(customer_name):
                    show_validation_error("Full Name", "Invalid name format")
                elif not validate_email(customer_email):
                    show_validation_error("Email", "Invalid email format")
                elif not validate_phone(customer_phone):
                    show_validation_error("Phone Number", "Invalid phone number format")
                else:
                    reservation_data = {
                        'type': 'Attraction',
                        'name': customer_name.strip(),
                        'email': customer_email.strip().lower(),
                        'phone': customer_phone.strip(),
                        'people': number_of_people,
                        'attraction': attraction_info['name'],
                        'location': selected_location,
                        'date': str(visit_date),
                        'time': visit_time,
                        'requests': special_requests.strip(),
                        'total_cost': total_cost
                    }
                    
                    result = st.session_state.reservation_manager.make_reservation(reservation_data)
                    
                    if result['success']:
                        st.success(f"✅ Attraction booking confirmed! Your booking ID is: {result['id']}")
                        st.info(f"📧 You can find your booking later using email: {customer_email.strip().lower()}")
                        st.balloons()
                        
                        # Show booking summary
                        with st.expander("📋 Booking Summary", expanded=True):
                            st.write(f"**Booking ID:** {result['id']}")
                            st.write(f"**Customer:** {customer_name.strip()}")
                            st.write(f"**Email:** {customer_email.strip().lower()}")
                            st.write(f"**Phone:** {customer_phone.strip()}")
                            st.write(f"**Attraction:** {attraction_info['name']}")
                            st.write(f"**Location:** {selected_location}")
                            st.write(f"**Visit Date:** {visit_date}")
                            st.write(f"**Visit Time:** {visit_time}")
                            st.write(f"**Party Size:** {number_of_people} people")
                            cost_text = "Free Entry!" if total_cost == 0 else f"LKR {total_cost:,}"
                            st.write(f"**Total Cost:** {cost_text}")
                            if special_requests.strip():
                                st.write(f"**Special Requests:** {special_requests.strip()}")
                    else:
                        st.error(f"❌ Error making reservation: {result.get('error', 'Unknown error')}")

# ============================================================================
# PAGE: MY BOOKINGS
# ============================================================================

elif page == "🎫 My Bookings":
    st.title("🎫 My Bookings")
    
    st.markdown("Manage your reservations and view booking history")
    st.success("✅ Booking management system is active!")
    
    # Initialize reservation manager
    if 'reservation_manager' not in st.session_state:
        st.session_state.reservation_manager = SimpleReservationManager()
    
    # Customer lookup
    st.header("🔍 Find Your Bookings")
    customer_email = st.text_input("Enter your email address", placeholder="your.email@example.com")
    
    if customer_email:
        reservations = st.session_state.reservation_manager.get_reservations_by_email(customer_email)
        
        if reservations:
            st.success(f"Found {len(reservations)} booking(s)")
            
            # Display reservations
            for reservation in reservations:
                entity_name = reservation.get('restaurant') or reservation.get('hotel') or reservation.get('attraction')
                with st.expander(f"📋 {entity_name} - {reservation['id']}", expanded=True):
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.write(f"**Type:** {reservation['type']}")
                        st.write(f"**Location:** {reservation['location']}")
                        st.write(f"**Status:** {reservation['status']}")
                    
                    with col2:
                        if reservation['type'] == 'Hotel':
                            st.write(f"**Check-in:** {reservation['check_in']}")
                            st.write(f"**Check-out:** {reservation['check_out']}")
                        else:
                            st.write(f"**Date:** {reservation['date']}")
                        st.write(f"**People:** {reservation['people']}")
                        
                        if 'total_cost' in reservation:
                            try:
                                cost = int(reservation['total_cost'])
                                st.write(f"**Cost:** LKR {cost:,}")
                            except (ValueError, TypeError):
                                st.write(f"**Cost:** {reservation['total_cost']}")
                        elif 'estimated_cost' in reservation:
                            try:
                                cost = int(reservation['estimated_cost'])
                                st.write(f"**Estimated Cost:** LKR {cost:,}")
                            except (ValueError, TypeError):
                                st.write(f"**Estimated Cost:** {reservation['estimated_cost']}")
                    
                    with col3:
                        if reservation.get('requests'):
                            st.write(f"**Special Requests:** {reservation['requests']}")
                        
                        # Cancel button
                        if reservation['status'] == 'Confirmed':
                            if st.button(f"❌ Cancel Booking", key=f"cancel_{reservation['id']}"):
                                result = st.session_state.reservation_manager.cancel_reservation(reservation['id'])
                                if result['success']:
                                    st.success("Booking cancelled successfully!")
                                    st.rerun()
                                else:
                                    st.error(f"Error cancelling booking: {result.get('error', 'Unknown error')}")
        else:
            st.info("No bookings found for this email address.")
    
    # Simple booking statistics
    st.markdown("---")
    st.header("📊 Booking Statistics")
    
    try:
        # Load and count reservations
        with open("reservations.json", 'r') as f:
            all_reservations = json.load(f)
        
        if all_reservations:
            total_bookings = len(all_reservations)
            confirmed_bookings = len([r for r in all_reservations if r.get('status') == 'Confirmed'])
            cancelled_bookings = len([r for r in all_reservations if r.get('status') == 'Cancelled'])
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Total Bookings", total_bookings)
            with col2:
                st.metric("Confirmed", confirmed_bookings)
            with col3:
                st.metric("Cancelled", cancelled_bookings)
            
            # Show recent bookings
            st.subheader("Recent Bookings")
            recent = all_reservations[-5:] if len(all_reservations) > 5 else all_reservations
            for booking in reversed(recent):
                entity_name = booking.get('restaurant') or booking.get('hotel') or booking.get('attraction')
                st.write(f"• {booking['type']} - {entity_name} ({booking['status']})")
        else:
            st.info("No bookings in the system yet.")
    
    except FileNotFoundError:
        st.info("No booking data available yet.")
    except Exception as e:
        st.error(f"Error loading statistics: {str(e)}")

# ============================================================================
# PAGE: BUDGET PLANNER
# ============================================================================

elif page == "💰 Budget Planner":
    st.title("💰 Trip Budget Planner")
    
    st.markdown("Plan your trip budget and get cost estimates!")
    st.success("✅ Budget planner is ready to calculate your trip costs!")
    
    # Show sample calculation
    with st.expander("📊 Sample Budget Calculation", expanded=False):
        st.write("**Example: 3-day trip to Kandy for 2 people**")
        sample_loc = data['restaurants'][data['restaurants']['location'] == 'Kandy']
        if len(sample_loc) > 0:
            avg_meal = sample_loc['avg_cost_per_person'].median()
            st.write(f"• Average meal cost: LKR {avg_meal:.0f}/person")
            st.write(f"• 3 days × 3 meals × 2 people: LKR {(avg_meal * 3 * 3 * 2):,.0f}")
        sample_hotels = data['hotels'][data['hotels']['location'] == 'Kandy']
        if len(sample_hotels) > 0:
            avg_hotel = sample_hotels['price_per_night'].median()
            st.write(f"• Average hotel cost: LKR {avg_hotel:.0f}/night")
            st.write(f"• 2 nights: LKR {(avg_hotel * 2):,.0f}")
        st.write("**Use the calculator below for your custom trip!**")
    st.success("✅ Budget planner is ready to help you plan your trip!")
    
    # Debug info
    st.write("✅ Budget Planner page loaded successfully!")
    
    col1, col2 = st.columns(2)
    
    with col1:
        trip_location = st.selectbox("Destination", DataGenerator.LOCATIONS)
        num_days = st.number_input("Number of Days", min_value=1, max_value=14, value=3)
        num_people = st.number_input("Number of People", min_value=1, max_value=10, value=2)
    
    with col2:
        meals_per_day = st.number_input("Meals per Day", min_value=1, max_value=5, value=3)
        num_attractions = st.number_input("Attractions to Visit", min_value=1, max_value=20, value=5)
        hotel_nights = st.number_input("Hotel Nights", min_value=0, max_value=14, value=max(0, num_days-1))
    
    if st.button("📊 Calculate Budget", type="primary"):
        # Get location data
        loc_rest = data['restaurants'][data['restaurants']['location'] == trip_location]
        loc_hotels = data['hotels'][data['hotels']['location'] == trip_location]
        loc_attr = data['attractions'][data['attractions']['location'] == trip_location]
        
        # Calculate costs
        total_meals = num_days * meals_per_day * num_people
        
        food_cost = 0
        if len(loc_rest) > 0:
            avg_meal_cost = loc_rest['avg_cost_per_person'].median()
            food_cost = avg_meal_cost * total_meals
        
        accommodation_cost = 0
        if len(loc_hotels) > 0 and hotel_nights > 0:
            avg_hotel_cost = loc_hotels['price_per_night'].median()
            accommodation_cost = avg_hotel_cost * hotel_nights
        
        attraction_cost = 0
        if len(loc_attr) > 0:
            # Select cheapest attractions up to num_attractions
            selected_attractions = loc_attr.nsmallest(min(num_attractions, len(loc_attr)), 'entry_fee')
            attraction_cost = selected_attractions['entry_fee'].sum() * num_people
        
        total_cost = food_cost + accommodation_cost + attraction_cost
        
        # Display results
        st.markdown("---")
        st.header("💵 Budget Breakdown")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("🍽️ Food", f"LKR {food_cost:,.0f}")
        with col2:
            st.metric("🏨 Accommodation", f"LKR {accommodation_cost:,.0f}")
        with col3:
            st.metric("🎯 Attractions", f"LKR {attraction_cost:,.0f}")
        with col4:
            st.metric("💰 TOTAL", f"LKR {total_cost:,.0f}")
        
        # Simple breakdown table
        st.markdown("---")
        st.subheader("📊 Detailed Breakdown")
        
        breakdown_data = {
            'Category': ['Food', 'Accommodation', 'Attractions', 'TOTAL'],
            'Total Cost (LKR)': [f"{food_cost:,.0f}", f"{accommodation_cost:,.0f}", 
                                f"{attraction_cost:,.0f}", f"{total_cost:,.0f}"],
            'Per Person (LKR)': [f"{food_cost/num_people:,.0f}", f"{accommodation_cost/num_people:,.0f}", 
                                f"{attraction_cost/num_people:,.0f}", f"{total_cost/num_people:,.0f}"]
        }
        
        breakdown_df = pd.DataFrame(breakdown_data)
        st.table(breakdown_df)
        
        # Budget recommendations
        st.markdown("---")
        st.subheader("💡 Budget Analysis")
        
        per_person_total = total_cost / num_people
        
        if per_person_total < 20000:
            st.success("✅ **Budget-friendly trip!** Great for backpackers and budget travelers.")
        elif per_person_total < 50000:
            st.info("✅ **Moderate budget.** Good balance of comfort and affordability.")
        else:
            st.warning("✅ **Premium trip.** Luxury accommodations and fine dining expected.")
        
        # Suggest cheaper alternatives
        st.markdown("---")
        st.subheader("💸 Money-Saving Tips")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Budget Restaurants:**")
            if len(loc_rest) > 0:
                budget_rest = loc_rest.nsmallest(3, 'avg_cost_per_person')
                for _, row in budget_rest.iterrows():
                    st.write(f"• {row['name']}: LKR {row['avg_cost_per_person']}/person")
            else:
                st.write("No restaurant data available for this location")
        
        with col2:
            st.markdown("**Budget Hotels:**")
            if len(loc_hotels) > 0:
                budget_hotels = loc_hotels.nsmallest(3, 'price_per_night')
                for _, row in budget_hotels.iterrows():
                    st.write(f"• {row['name']}: LKR {row['price_per_night']}/night")
            else:
                st.write("No hotel data available for this location")
        
        # Free attractions
        if len(loc_attr) > 0:
            free_attractions = loc_attr[loc_attr['entry_fee'] == 0]
            if len(free_attractions) > 0:
                st.markdown("---")
                st.subheader("🆓 Free Attractions")
                for _, row in free_attractions.iterrows():
                    st.write(f"• {row['name']} - {row['category']} (⭐{row['rating']})")

# ============================================================================
# PAGE: ANALYTICS & VISUALIZATIONS
# ============================================================================

elif page == "📊 Analytics":
    st.title("📊 Tourism Analytics Dashboard")
    
    # Overview metrics
    st.header("📈 Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        avg_rest_rating = data['restaurants']['rating'].mean()
        st.metric("Avg Restaurant Rating", f"⭐ {avg_rest_rating:.2f}")
    
    with col2:
        avg_hotel_rating = data['hotels']['rating'].mean()
        st.metric("Avg Hotel Rating", f"⭐ {avg_hotel_rating:.2f}")
    
    with col3:
        avg_attr_rating = data['attractions']['rating'].mean()
        st.metric("Avg Attraction Rating", f"⭐ {avg_attr_rating:.2f}")
    
    with col4:
        avg_hotel_price = data['hotels']['price_per_night'].mean()
        st.metric("Avg Hotel Price", f"LKR {avg_hotel_price:,.0f}")
    
    st.markdown("---")
    
    # Visualization selector
    viz_type = st.selectbox(
        "Select Visualization",
        ["Ratings by Location", "Price Distribution", "Category Distribution", 
         "Price vs Rating", "Location Comparison"]
    )
    
    # Generate visualization based on selection
    if viz_type == "Ratings by Location":
        st.subheader("📊 Average Ratings by Location")
        
        entity_choice = st.radio("Select Entity Type", ["Restaurants", "Hotels", "Attractions"])
        
        if entity_choice == "Restaurants":
            df = data['restaurants']
        elif entity_choice == "Hotels":
            df = data['hotels']
        else:
            df = data['attractions']
        
        avg_ratings = df.groupby('location')['rating'].mean().sort_values(ascending=False)
        
        fig, ax = plt.subplots(figsize=(12, 6))
        colors = plt.cm.viridis(np.linspace(0, 1, len(avg_ratings)))
        bars = ax.bar(avg_ratings.index, avg_ratings.values, color=colors)
        
        ax.set_title(f'Average Ratings by Location - {entity_choice}', fontsize=16, fontweight='bold')
        ax.set_xlabel('Location', fontsize=12)
        ax.set_ylabel('Average Rating', fontsize=12)
        ax.set_ylim(0, 5)
        plt.xticks(rotation=45, ha='right')
        ax.grid(axis='y', alpha=0.3)
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.2f}', ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        st.pyplot(fig)
    
    elif viz_type == "Price Distribution":
        st.subheader("📊 Price Distribution")
        
        entity_choice = st.radio("Select Entity Type", ["Restaurants", "Hotels"])
        
        if entity_choice == "Restaurants":
            df = data['restaurants']
            price_col = 'avg_cost_per_person'
            title = 'Restaurant Price Distribution (Per Person)'
            xlabel = 'Average Cost (LKR)'
        else:
            df = data['hotels']
            price_col = 'price_per_night'
            title = 'Hotel Price Distribution (Per Night)'
            xlabel = 'Price Per Night (LKR)'
        
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.hist(df[price_col], bins=20, color='skyblue', edgecolor='black', alpha=0.7)
        ax.axvline(df[price_col].mean(), color='red', linestyle='--', linewidth=2, 
                  label=f'Mean: LKR {df[price_col].mean():.0f}')
        ax.axvline(df[price_col].median(), color='green', linestyle='--', linewidth=2, 
                  label=f'Median: LKR {df[price_col].median():.0f}')
        
        ax.set_title(title, fontsize=16, fontweight='bold')
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel('Frequency', fontsize=12)
        ax.legend()
        ax.grid(axis='y', alpha=0.3)
        plt.tight_layout()
        st.pyplot(fig)
    
    elif viz_type == "Category Distribution":
        st.subheader("📊 Category Distribution")
        
        entity_choice = st.radio("Select Entity Type", ["Restaurants", "Hotels", "Attractions"])
        
        if entity_choice == "Restaurants":
            df = data['restaurants']
            category_col = 'cuisine'
            title = 'Restaurant Cuisine Distribution'
        elif entity_choice == "Hotels":
            df = data['hotels']
            category_col = 'type'
            title = 'Hotel Type Distribution'
        else:
            df = data['attractions']
            category_col = 'category'
            title = 'Attraction Category Distribution'
        
        category_counts = df[category_col].value_counts()
        
        fig, ax = plt.subplots(figsize=(12, 6))
        colors = plt.cm.Paired(np.linspace(0, 1, len(category_counts)))
        bars = ax.barh(category_counts.index, category_counts.values, color=colors)
        
        ax.set_title(title, fontsize=16, fontweight='bold')
        ax.set_xlabel('Count', fontsize=12)
        ax.grid(axis='x', alpha=0.3)
        
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax.text(width, bar.get_y() + bar.get_height()/2.,
                   f'{int(width)}', ha='left', va='center', fontweight='bold')
        
        plt.tight_layout()
        st.pyplot(fig)
    
    elif viz_type == "Price vs Rating":
        st.subheader("📊 Price vs Rating Analysis")
        
        entity_choice = st.radio("Select Entity Type", ["Restaurants", "Hotels"])
        
        if entity_choice == "Restaurants":
            df = data['restaurants']
            price_col = 'avg_cost_per_person'
            xlabel = 'Average Cost Per Person (LKR)'
        else:
            df = data['hotels']
            price_col = 'price_per_night'
            xlabel = 'Price Per Night (LKR)'
        
        fig, ax = plt.subplots(figsize=(12, 6))
        scatter = ax.scatter(df[price_col], df['rating'], 
                           c=df['rating'], cmap='RdYlGn', 
                           s=100, alpha=0.6, edgecolors='black')
        plt.colorbar(scatter, label='Rating', ax=ax)
        
        # Trend line
        z = np.polyfit(df[price_col], df['rating'], 1)
        p = np.poly1d(z)
        ax.plot(df[price_col], p(df[price_col]), "r--", alpha=0.8, linewidth=2, label='Trend')
        
        ax.set_title(f'Price vs Rating - {entity_choice}', fontsize=16, fontweight='bold')
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel('Rating', fontsize=12)
        ax.grid(True, alpha=0.3)
        ax.legend()
        plt.tight_layout()
        st.pyplot(fig)
    
    elif viz_type == "Location Comparison":
        st.subheader("📊 Comprehensive Location Comparison")
        
        # Calculate stats for each location
        comparison_data = []
        for location in DataGenerator.LOCATIONS:
            loc_rest = data['restaurants'][data['restaurants']['location'] == location]
            loc_hotels = data['hotels'][data['hotels']['location'] == location]
            loc_attr = data['attractions'][data['attractions']['location'] == location]
            
            comparison_data.append({
                'Location': location,
                'Restaurants': len(loc_rest),
                'Hotels': len(loc_hotels),
                'Attractions': len(loc_attr),
                'Avg Rest Rating': loc_rest['rating'].mean() if len(loc_rest) > 0 else 0,
                'Avg Hotel Rating': loc_hotels['rating'].mean() if len(loc_hotels) > 0 else 0
            })
        
        comp_df = pd.DataFrame(comparison_data)
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Location Comparison Dashboard', fontsize=18, fontweight='bold')
        
        # Plot 1: Entity counts
        ax1 = axes[0, 0]
        x = np.arange(len(comp_df))
        width = 0.25
        ax1.bar(x - width, comp_df['Restaurants'], width, label='Restaurants', color='skyblue')
        ax1.bar(x, comp_df['Hotels'], width, label='Hotels', color='lightcoral')
        ax1.bar(x + width, comp_df['Attractions'], width, label='Attractions', color='lightgreen')
        ax1.set_xlabel('Location')
        ax1.set_ylabel('Count')
        ax1.set_title('Number of Entities by Location')
        ax1.set_xticks(x)
        ax1.set_xticklabels(comp_df['Location'], rotation=45, ha='right')
        ax1.legend()
        ax1.grid(axis='y', alpha=0.3)
        
        # Plot 2: Average ratings
        ax2 = axes[0, 1]
        x2 = np.arange(len(comp_df))
        width2 = 0.35
        ax2.bar(x2 - width2/2, comp_df['Avg Rest Rating'], width2, 
               label='Restaurants', color='orange')
        ax2.bar(x2 + width2/2, comp_df['Avg Hotel Rating'], width2, 
               label='Hotels', color='purple')
        ax2.set_xlabel('Location')
        ax2.set_ylabel('Average Rating')
        ax2.set_title('Average Ratings by Location')
        ax2.set_xticks(x2)
        ax2.set_xticklabels(comp_df['Location'], rotation=45, ha='right')
        ax2.legend()
        ax2.set_ylim(0, 5)
        ax2.grid(axis='y', alpha=0.3)
        
        # Plot 3: Total entities pie chart
        ax3 = axes[1, 0]
        total_entities = comp_df[['Restaurants', 'Hotels', 'Attractions']].sum()
        ax3.pie(total_entities, labels=['Restaurants', 'Hotels', 'Attractions'], 
               autopct='%1.1f%%', startangle=90, colors=['skyblue', 'lightcoral', 'lightgreen'])
        ax3.set_title('Overall Entity Distribution')
        
        # Plot 4: Data table
        ax4 = axes[1, 1]
        ax4.axis('tight')
        ax4.axis('off')
        table = ax4.table(cellText=comp_df.values, colLabels=comp_df.columns,
                         cellLoc='center', loc='center')
        table.auto_set_font_size(False)
        table.set_fontsize(9)
        table.scale(1, 2)
        
        plt.tight_layout()
        st.pyplot(fig)

# ============================================================================
# PAGE: EMERGENCY SERVICES
# ============================================================================

elif page == "🚨 Emergency Services":
    st.title("🚨 Emergency Services")
    
    st.warning("⚠️ In case of emergency, call 1990 (Police) or 110 (Medical)")
    
    st.markdown("---")
    
    # Location selector
    emergency_location = st.selectbox("Select Location", DataGenerator.LOCATIONS)
    
    # Get emergency services for location
    emergency_services = data['emergency'][data['emergency']['location'] == emergency_location]
    
    # Display by service type
    st.header(f"Emergency Services in {emergency_location}")
    
    service_types = emergency_services['service_type'].unique()
    
    for service_type in service_types:
        services = emergency_services[emergency_services['service_type'] == service_type]
        
        with st.expander(f"🏥 {service_type}", expanded=True):
            for _, row in services.iterrows():
                col1, col2 = st.columns([2, 1])
                with col1:
                    st.markdown(f"**{row['name']}**")
                with col2:
                    st.markdown(f"📞 {row['contact']}")
                    st.markdown(f"🚨 Emergency: {row['emergency_number']}")
                st.markdown("---")
    
    # All emergency contacts
    st.markdown("---")
    st.header("📋 All Emergency Contacts")
    
    # Display all emergency services
    display_df = emergency_services[['name', 'service_type', 'contact', 'emergency_number']]
    st.dataframe(display_df, use_container_width=True)
    
    # National emergency numbers
    st.markdown("---")
    st.header("🇱🇰 National Emergency Numbers")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("**🚓 Police**\n\n1990 or 119")
    
    with col2:
        st.success("**🏥 Medical Emergency**\n\n110 or 1990")
    
    with col3:
        st.warning("**🚒 Fire & Rescue**\n\n110")

# ============================================================================
# PAGE: ABOUT
# ============================================================================

elif page == "ℹ️ About":
    st.title("ℹ️ About Sri Lanka Tourism Assistant")
    
    st.markdown("""
    ## 🇱🇰 Welcome to Sri Lanka Tourism Assistant
    
    This comprehensive tourism information system helps you explore the beautiful island of Sri Lanka!
    
    ### ✨ Features
    
    - **📍 Explore Locations**: Browse through 7 major destinations in Sri Lanka
    - **🔍 Smart Search**: Filter and search restaurants, hotels, and attractions
    - **💡 Recommendations**: Get personalized suggestions based on your preferences
    - **💰 Budget Planner**: Plan your trip with detailed cost estimates
    - **📊 Analytics**: Visualize tourism data with interactive charts
    - **🚨 Emergency Services**: Quick access to emergency contacts
    
    ### 📊 System Statistics
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("🍽️ Restaurants", len(data['restaurants']))
    with col2:
        st.metric("🏨 Hotels", len(data['hotels']))
    with col3:
        st.metric("🎯 Attractions", len(data['attractions']))
    
    st.markdown("""
    ### 🎯 Destinations Covered
    
    - **Kandy** - Cultural Capital
    - **Galle** - Historic Fort City
    - **Nuwara Eliya** - Hill Country Paradise
    - **Sigiriya** - Ancient Rock Fortress
    - **Colombo** - Commercial Capital
    - **Ella** - Mountain Town Beauty
    - **Mirissa** - Beach Paradise
    
    ### 🛠️ Technology Stack
    
    - **Backend**: Python with OOP principles
    - **Data Processing**: Pandas, NumPy
    - **Visualization**: Matplotlib, Seaborn
    - **Web Interface**: Streamlit
    - **Data Storage**: CSV files
    
    ### 👨‍💻 Project Information
    
    This is a comprehensive Python project demonstrating:
    - Object-Oriented Programming with inheritance
    - Data analysis and statistical operations
    - Data visualization techniques
    - Rule-based recommendation systems
    - Interactive web development
    
    ### 📝 How to Use
    
    1. **Explore Locations**: Start by browsing different destinations
    2. **Search**: Use filters to find exactly what you need
    3. **Get Recommendations**: Let the system suggest the best options
    4. **Plan Budget**: Calculate trip costs with the budget planner
    5. **Analyze**: View analytics to compare locations
    
    ### 🙏 Thank You!
    
    Thank you for using Sri Lanka Tourism Assistant. We hope this helps you plan an amazing trip to Sri Lanka!
    
    ---
    
    **Made with ❤️ for tourists exploring Sri Lanka**
    """)
    
    st.balloons()

# ============================================================================
# FOOTER
# ============================================================================

# ============================================================================
# DEBUG: CATCH-ALL FOR UNMATCHED PAGES
# ============================================================================

else:
    st.title("🚫 Page Not Found")
    st.error(f"Unknown page selected: '{page}'")
    st.write("Available pages:")
    pages = ["🏠 Home", "📍 Explore Locations", "🔍 Search & Filter", 
             "💡 Recommendations", "📝 Make Reservation", "🎫 My Bookings",
             "💰 Budget Planner", "📊 Analytics", 
             "🚨 Emergency Services", "ℹ️ About"]
    for p in pages:
        st.write(f"- {p}")
    st.write(f"Current selection: '{page}'")
    st.write(f"Type: {type(page)}")
    st.write(f"Length: {len(page)}")
    st.write(f"Repr: {repr(page)}")

# ============================================================================
# FOOTER
# ============================================================================

st.sidebar.markdown("---")
st.sidebar.markdown("### 🌟 Sri Lanka Tourism")
st.sidebar.markdown("Made with ❤️ using Streamlit")
st.sidebar.markdown("© 2025 Tourism Assistant")