"""
Sri Lanka Tourism Assistant - Complete Backend System
A comprehensive tourism information system for Sri Lanka with OOP, data analysis, and visualization
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import random
import warnings
import json
import os
from uuid import uuid4
warnings.filterwarnings('ignore')

# Set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# ============================================================================
# DATA GENERATION MODULE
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
    
    CUISINES = ['Sri Lankan', 'Indian', 'Chinese', 'Continental', 'Seafood', 'Italian', 'Cafe']
    HOTEL_TYPES = ['Luxury', 'Boutique', 'Resort', 'Budget', 'Heritage']
    FACILITIES = ['WiFi', 'Pool', 'Spa', 'Restaurant', 'Bar', 'Gym', 'Parking', 'AC']
    
    @classmethod
    def generate_restaurants(cls):
        """Generate restaurant data for all locations"""
        data = []
        for location in cls.LOCATIONS:
            restaurants = cls.RESTAURANTS.get(location, [])
            for rest in restaurants:
                data.append({
                    'id': f"R{len(data)+1:03d}",
                    'name': rest,
                    'location': location,
                    'cuisine': random.choice(cls.CUISINES),
                    'rating': round(random.uniform(3.5, 5.0), 1),
                    'price_range': random.choice(['₨', '₨₨', '₨₨₨', '₨₨₨₨']),
                    'avg_cost_per_person': random.randint(500, 5000),
                    'reviews_count': random.randint(50, 1000),
                    'opening_hours': '10:00 AM - 10:00 PM',
                    'contact': f"+94-{random.randint(70, 77)}-{random.randint(1000000, 9999999)}"
                })
        return pd.DataFrame(data)
    
    @classmethod
    def generate_hotels(cls):
        """Generate hotel data for all locations"""
        data = []
        for location in cls.LOCATIONS:
            hotels = cls.HOTELS.get(location, [])
            for hotel in hotels:
                facilities = random.sample(cls.FACILITIES, random.randint(4, 7))
                data.append({
                    'id': f"H{len(data)+1:03d}",
                    'name': hotel,
                    'location': location,
                    'type': random.choice(cls.HOTEL_TYPES),
                    'star_rating': random.choice([3, 4, 5]),
                    'rating': round(random.uniform(3.5, 5.0), 1),
                    'price_per_night': random.randint(3000, 50000),
                    'facilities': ', '.join(facilities),
                    'rooms_available': random.randint(10, 100),
                    'reviews_count': random.randint(100, 2000),
                    'contact': f"+94-{random.randint(70, 77)}-{random.randint(1000000, 9999999)}"
                })
        return pd.DataFrame(data)
    
    @classmethod
    def generate_attractions(cls):
        """Generate attraction data for all locations"""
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
                    'reviews_count': random.randint(100, 3000),
                    'best_time': random.choice(['Morning', 'Afternoon', 'Evening', 'All Day']),
                    'contact': f"+94-{random.randint(70, 77)}-{random.randint(1000000, 9999999)}"
                })
        return pd.DataFrame(data)
    
    @classmethod
    def generate_emergency_services(cls):
        """Generate emergency services data"""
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
                    'emergency_number': '1990' if service == 'Police Station' else '110',
                    'available_24_7': True
                })
        return pd.DataFrame(data)

# ============================================================================
# CORE OOP STRUCTURE - BASE CLASSES
# ============================================================================

class TourismEntity:
    """Base class for all tourism entities - demonstrates OOP inheritance"""
    
    def __init__(self, entity_id, name, location, rating, contact):
        self.entity_id = entity_id
        self.name = name
        self.location = location
        self.rating = rating
        self.contact = contact
    
    def get_info(self):
        """Return basic information about the entity"""
        return {
            'ID': self.entity_id,
            'Name': self.name,
            'Location': self.location,
            'Rating': self.rating,
            'Contact': self.contact
        }
    
    def __str__(self):
        return f"{self.name} in {self.location}"

class Service(TourismEntity):
    """Abstract base class for service-based entities"""
    
    def __init__(self, entity_id, name, location, rating, contact, service_type):
        super().__init__(entity_id, name, location, rating, contact)
        self.service_type = service_type
    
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

class Restaurant(Service):
    """Restaurant class with specific attributes"""
    
    def __init__(self, entity_id, name, location, rating, contact, cuisine, 
                 price_range, avg_cost, reviews_count):
        super().__init__(entity_id, name, location, rating, contact, 'Restaurant')
        self.cuisine = cuisine
        self.price_range = price_range
        self.avg_cost = avg_cost
        self.reviews_count = reviews_count
    
    def get_price_category(self):
        """Return price category"""
        if self.avg_cost < 1000:
            return "Budget"
        elif self.avg_cost < 2500:
            return "Moderate"
        else:
            return "Premium"
    
    def get_info(self):
        info = super().get_info()
        info.update({
            'Cuisine': self.cuisine,
            'Price Range': self.price_range,
            'Avg Cost': f"LKR {self.avg_cost}",
            'Reviews': self.reviews_count,
            'Category': self.get_rating_category()
        })
        return info

class Hotel(Service):
    """Hotel class with specific attributes"""
    
    def __init__(self, entity_id, name, location, rating, contact, hotel_type,
                 star_rating, price_per_night, facilities, rooms_available):
        super().__init__(entity_id, name, location, rating, contact, 'Hotel')
        self.hotel_type = hotel_type
        self.star_rating = star_rating
        self.price_per_night = price_per_night
        self.facilities = facilities.split(', ') if isinstance(facilities, str) else facilities
        self.rooms_available = rooms_available
    
    def has_facility(self, facility):
        """Check if hotel has a specific facility"""
        return facility in self.facilities
    
    def get_info(self):
        info = super().get_info()
        info.update({
            'Type': self.hotel_type,
            'Stars': self.star_rating,
            'Price/Night': f"LKR {self.price_per_night}",
            'Facilities': ', '.join(self.facilities),
            'Rooms Available': self.rooms_available,
            'Category': self.get_rating_category()
        })
        return info

class Attraction(TourismEntity):
    """Attraction class for places to visit"""
    
    def __init__(self, entity_id, name, location, rating, contact, category,
                 entry_fee, visit_duration, best_time):
        super().__init__(entity_id, name, location, rating, contact)
        self.category = category
        self.entry_fee = entry_fee
        self.visit_duration = visit_duration
        self.best_time = best_time
    
    def is_free_entry(self):
        """Check if attraction has free entry"""
        return self.entry_fee == 0
    
    def get_info(self):
        info = super().get_info()
        info.update({
            'Category': self.category,
            'Entry Fee': f"LKR {self.entry_fee}" if self.entry_fee > 0 else "Free",
            'Duration': f"{self.visit_duration} hours",
            'Best Time': self.best_time,
            'Rating Category': self.get_rating_category()
        })
        return info
    
    def get_rating_category(self):
        """Categorize rating"""
        if self.rating >= 4.5:
            return "Must Visit"
        elif self.rating >= 4.0:
            return "Highly Recommended"
        elif self.rating >= 3.5:
            return "Worth Visiting"
        else:
            return "Optional"

class EmergencyService(TourismEntity):
    """Emergency service class"""
    
    def __init__(self, entity_id, name, location, contact, service_type, 
                 emergency_number, available_24_7):
        super().__init__(entity_id, name, location, 5.0, contact)
        self.service_type = service_type
        self.emergency_number = emergency_number
        self.available_24_7 = available_24_7
    
    def get_info(self):
        info = super().get_info()
        info.update({
            'Service Type': self.service_type,
            'Emergency Number': self.emergency_number,
            'Available': '24/7' if self.available_24_7 else 'Limited Hours'
        })
        return info

# ============================================================================
# RESERVATION SYSTEM - BOOKING CLASSES
# ============================================================================

class Reservation:
    """Base class for all reservations"""
    
    def __init__(self, customer_name, customer_email, customer_phone, 
                 entity_id, entity_name, location, reservation_date, 
                 number_of_people, special_requests=""):
        self.reservation_id = str(uuid4())[:8].upper()
        self.customer_name = customer_name
        self.customer_email = customer_email
        self.customer_phone = customer_phone
        self.entity_id = entity_id
        self.entity_name = entity_name
        self.location = location
        self.reservation_date = reservation_date
        self.number_of_people = number_of_people
        self.special_requests = special_requests
        self.booking_timestamp = datetime.now()
        self.status = "Confirmed"
    
    def get_reservation_info(self):
        """Get basic reservation information"""
        return {
            'Reservation ID': self.reservation_id,
            'Customer': self.customer_name,
            'Email': self.customer_email,
            'Phone': self.customer_phone,
            'Entity': self.entity_name,
            'Location': self.location,
            'Date': self.reservation_date.strftime('%Y-%m-%d'),
            'People': self.number_of_people,
            'Status': self.status,
            'Booked On': self.booking_timestamp.strftime('%Y-%m-%d %H:%M')
        }
    
    def cancel_reservation(self):
        """Cancel the reservation"""
        self.status = "Cancelled"
    
    def to_dict(self):
        """Convert reservation to dictionary for storage"""
        return {
            'reservation_id': self.reservation_id,
            'customer_name': self.customer_name,
            'customer_email': self.customer_email,
            'customer_phone': self.customer_phone,
            'entity_id': self.entity_id,
            'entity_name': self.entity_name,
            'location': self.location,
            'reservation_date': self.reservation_date.isoformat(),
            'number_of_people': self.number_of_people,
            'special_requests': self.special_requests,
            'booking_timestamp': self.booking_timestamp.isoformat(),
            'status': self.status,
            'reservation_type': self.__class__.__name__
        }

class RestaurantReservation(Reservation):
    """Restaurant reservation with specific attributes"""
    
    def __init__(self, customer_name, customer_email, customer_phone,
                 entity_id, entity_name, location, reservation_date,
                 number_of_people, reservation_time, cuisine_type,
                 special_requests=""):
        super().__init__(customer_name, customer_email, customer_phone,
                        entity_id, entity_name, location, reservation_date,
                        number_of_people, special_requests)
        self.reservation_time = reservation_time
        self.cuisine_type = cuisine_type
        self.estimated_cost = self.calculate_estimated_cost()
    
    def calculate_estimated_cost(self):
        """Calculate estimated cost based on number of people"""
        # Base cost estimation (would normally come from restaurant data)
        base_cost_per_person = random.randint(1500, 4000)  # LKR
        return base_cost_per_person * self.number_of_people
    
    def get_reservation_info(self):
        info = super().get_reservation_info()
        info.update({
            'Time': self.reservation_time,
            'Cuisine': self.cuisine_type,
            'Estimated Cost': f"LKR {self.estimated_cost:,}"
        })
        return info
    
    def to_dict(self):
        data = super().to_dict()
        data.update({
            'reservation_time': self.reservation_time,
            'cuisine_type': self.cuisine_type,
            'estimated_cost': self.estimated_cost
        })
        return data

class HotelReservation(Reservation):
    """Hotel reservation with specific attributes"""
    
    def __init__(self, customer_name, customer_email, customer_phone,
                 entity_id, entity_name, location, check_in_date,
                 check_out_date, number_of_people, room_type,
                 number_of_rooms, special_requests=""):
        # For hotels, reservation_date is check_in_date
        super().__init__(customer_name, customer_email, customer_phone,
                        entity_id, entity_name, location, check_in_date,
                        number_of_people, special_requests)
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.room_type = room_type
        self.number_of_rooms = number_of_rooms
        self.number_of_nights = (check_out_date - check_in_date).days
        self.total_cost = self.calculate_total_cost()
    
    def calculate_total_cost(self):
        """Calculate total cost for hotel stay"""
        # Base cost estimation (would normally come from hotel data)
        base_cost_per_night = random.randint(8000, 25000)  # LKR
        return base_cost_per_night * self.number_of_nights * self.number_of_rooms
    
    def get_reservation_info(self):
        info = super().get_reservation_info()
        info.update({
            'Check-in': self.check_in_date.strftime('%Y-%m-%d'),
            'Check-out': self.check_out_date.strftime('%Y-%m-%d'),
            'Nights': self.number_of_nights,
            'Room Type': self.room_type,
            'Rooms': self.number_of_rooms,
            'Total Cost': f"LKR {self.total_cost:,}"
        })
        return info
    
    def to_dict(self):
        data = super().to_dict()
        data.update({
            'check_in_date': self.check_in_date.isoformat(),
            'check_out_date': self.check_out_date.isoformat(),
            'room_type': self.room_type,
            'number_of_rooms': self.number_of_rooms,
            'number_of_nights': self.number_of_nights,
            'total_cost': self.total_cost
        })
        return data

class AttractionReservation(Reservation):
    """Attraction booking with specific attributes"""
    
    def __init__(self, customer_name, customer_email, customer_phone,
                 entity_id, entity_name, location, visit_date,
                 number_of_people, visit_time, category,
                 special_requests=""):
        super().__init__(customer_name, customer_email, customer_phone,
                        entity_id, entity_name, location, visit_date,
                        number_of_people, special_requests)
        self.visit_time = visit_time
        self.category = category
        self.total_cost = self.calculate_total_cost()
    
    def calculate_total_cost(self):
        """Calculate total cost for attraction visit"""
        # Base cost estimation (would normally come from attraction data)
        base_entry_fee = random.choice([0, 500, 1000, 1500, 2000, 3000])  # LKR
        return base_entry_fee * self.number_of_people
    
    def get_reservation_info(self):
        info = super().get_reservation_info()
        info.update({
            'Visit Time': self.visit_time,
            'Category': self.category,
            'Total Cost': f"LKR {self.total_cost:,}" if self.total_cost > 0 else "Free"
        })
        return info
    
    def to_dict(self):
        data = super().to_dict()
        data.update({
            'visit_time': self.visit_time,
            'category': self.category,
            'total_cost': self.total_cost
        })
        return data

# ============================================================================
# RESERVATION MANAGER - FILE HANDLING & BOOKING MANAGEMENT
# ============================================================================

class ReservationManager:
    """Manages all reservations with file handling capabilities"""
    
    def __init__(self, data_folder='reservations_data'):
        self.data_folder = data_folder
        self.reservations_file = os.path.join(data_folder, 'reservations.json')
        self.customers_file = os.path.join(data_folder, 'customers.csv')
        self.stats_file = os.path.join(data_folder, 'booking_stats.json')
        
        # Create data folder if it doesn't exist
        if not os.path.exists(data_folder):
            os.makedirs(data_folder)
        
        # Initialize files if they don't exist
        self._initialize_files()
    
    def _initialize_files(self):
        """Initialize reservation files if they don't exist"""
        # Initialize reservations file
        if not os.path.exists(self.reservations_file):
            with open(self.reservations_file, 'w') as f:
                json.dump([], f)
        
        # Initialize customers file
        if not os.path.exists(self.customers_file):
            df = pd.DataFrame(columns=['customer_name', 'customer_email', 'customer_phone', 
                                     'total_bookings', 'total_spent', 'last_booking'])
            df.to_csv(self.customers_file, index=False)
        
        # Initialize stats file
        if not os.path.exists(self.stats_file):
            stats = {
                'total_reservations': 0,
                'total_revenue': 0,
                'reservations_by_type': {'RestaurantReservation': 0, 'HotelReservation': 0, 'AttractionReservation': 0},
                'reservations_by_location': {},
                'last_updated': datetime.now().isoformat()
            }
            with open(self.stats_file, 'w') as f:
                json.dump(stats, f, indent=2)
    
    def make_reservation(self, reservation):
        """Add a new reservation to the system"""
        try:
            # Load existing reservations
            with open(self.reservations_file, 'r') as f:
                reservations = json.load(f)
            
            # Add new reservation
            reservations.append(reservation.to_dict())
            
            # Save back to file
            with open(self.reservations_file, 'w') as f:
                json.dump(reservations, f, indent=2, default=str)
            
            # Update customer data
            self._update_customer_data(reservation)
            
            # Update statistics
            self._update_stats(reservation)
            
            return {
                'success': True,
                'reservation_id': reservation.reservation_id,
                'message': f'Reservation confirmed! Your booking ID is {reservation.reservation_id}'
            }
        
        except Exception as e:
            return {
                'success': False,
                'message': f'Error making reservation: {str(e)}'
            }
    
    def _update_customer_data(self, reservation):
        """Update customer information in CSV file"""
        try:
            # Load existing customers
            customers_df = pd.read_csv(self.customers_file)
            
            # Check if customer exists
            existing_customer = customers_df[customers_df['customer_email'] == reservation.customer_email]
            
            if len(existing_customer) > 0:
                # Update existing customer
                idx = existing_customer.index[0]
                customers_df.loc[idx, 'total_bookings'] += 1
                
                # Calculate cost based on reservation type
                if hasattr(reservation, 'total_cost'):
                    customers_df.loc[idx, 'total_spent'] += reservation.total_cost
                elif hasattr(reservation, 'estimated_cost'):
                    customers_df.loc[idx, 'total_spent'] += reservation.estimated_cost
                
                customers_df.loc[idx, 'last_booking'] = datetime.now().strftime('%Y-%m-%d')
            else:
                # Add new customer
                cost = 0
                if hasattr(reservation, 'total_cost'):
                    cost = reservation.total_cost
                elif hasattr(reservation, 'estimated_cost'):
                    cost = reservation.estimated_cost
                
                new_customer = {
                    'customer_name': reservation.customer_name,
                    'customer_email': reservation.customer_email,
                    'customer_phone': reservation.customer_phone,
                    'total_bookings': 1,
                    'total_spent': cost,
                    'last_booking': datetime.now().strftime('%Y-%m-%d')
                }
                customers_df = pd.concat([customers_df, pd.DataFrame([new_customer])], ignore_index=True)
            
            # Save updated customer data
            customers_df.to_csv(self.customers_file, index=False)
        
        except Exception as e:
            print(f"Error updating customer data: {e}")
    
    def _update_stats(self, reservation):
        """Update booking statistics"""
        try:
            # Load existing stats
            with open(self.stats_file, 'r') as f:
                stats = json.load(f)
            
            # Update stats
            stats['total_reservations'] += 1
            
            # Update revenue
            if hasattr(reservation, 'total_cost'):
                stats['total_revenue'] += reservation.total_cost
            elif hasattr(reservation, 'estimated_cost'):
                stats['total_revenue'] += reservation.estimated_cost
            
            # Update by type
            res_type = reservation.__class__.__name__
            if res_type in stats['reservations_by_type']:
                stats['reservations_by_type'][res_type] += 1
            else:
                stats['reservations_by_type'][res_type] = 1
            
            # Update by location
            location = reservation.location
            if location in stats['reservations_by_location']:
                stats['reservations_by_location'][location] += 1
            else:
                stats['reservations_by_location'][location] = 1
            
            stats['last_updated'] = datetime.now().isoformat()
            
            # Save updated stats
            with open(self.stats_file, 'w') as f:
                json.dump(stats, f, indent=2)
        
        except Exception as e:
            print(f"Error updating stats: {e}")
    
    def get_all_reservations(self):
        """Get all reservations from file"""
        try:
            with open(self.reservations_file, 'r') as f:
                reservations_data = json.load(f)
            return reservations_data
        except Exception as e:
            print(f"Error loading reservations: {e}")
            return []
    
    def get_reservations_by_customer(self, customer_email):
        """Get all reservations for a specific customer"""
        all_reservations = self.get_all_reservations()
        customer_reservations = [r for r in all_reservations if r['customer_email'] == customer_email]
        return customer_reservations
    
    def get_reservation_by_id(self, reservation_id):
        """Get a specific reservation by ID"""
        all_reservations = self.get_all_reservations()
        for reservation in all_reservations:
            if reservation['reservation_id'] == reservation_id:
                return reservation
        return None
    
    def cancel_reservation(self, reservation_id):
        """Cancel a reservation"""
        try:
            # Load reservations
            with open(self.reservations_file, 'r') as f:
                reservations = json.load(f)
            
            # Find and cancel reservation
            for reservation in reservations:
                if reservation['reservation_id'] == reservation_id:
                    reservation['status'] = 'Cancelled'
                    break
            else:
                return {'success': False, 'message': 'Reservation not found'}
            
            # Save updated reservations
            with open(self.reservations_file, 'w') as f:
                json.dump(reservations, f, indent=2, default=str)
            
            return {'success': True, 'message': 'Reservation cancelled successfully'}
        
        except Exception as e:
            return {'success': False, 'message': f'Error cancelling reservation: {str(e)}'}
    
    def get_booking_statistics(self):
        """Get comprehensive booking statistics"""
        try:
            with open(self.stats_file, 'r') as f:
                stats = json.load(f)
            return stats
        except Exception as e:
            print(f"Error loading stats: {e}")
            return {}
    
    def get_customer_data(self):
        """Get customer data as DataFrame"""
        try:
            return pd.read_csv(self.customers_file)
        except Exception as e:
            print(f"Error loading customer data: {e}")
            return pd.DataFrame()
    
    def export_reservations_to_csv(self, filename='all_reservations.csv'):
        """Export all reservations to CSV format"""
        try:
            reservations_data = self.get_all_reservations()
            if reservations_data:
                df = pd.DataFrame(reservations_data)
                export_path = os.path.join(self.data_folder, filename)
                df.to_csv(export_path, index=False)
                return {'success': True, 'path': export_path}
            else:
                return {'success': False, 'message': 'No reservations to export'}
        except Exception as e:
            return {'success': False, 'message': f'Error exporting: {str(e)}'}
    
    def generate_reservation_report(self, start_date=None, end_date=None):
        """Generate detailed reservation report"""
        reservations = self.get_all_reservations()
        
        if not reservations:
            return {'message': 'No reservations found'}
        
        # Convert to DataFrame for analysis
        df = pd.DataFrame(reservations)
        df['booking_timestamp'] = pd.to_datetime(df['booking_timestamp'])
        
        # Filter by date range if provided
        if start_date:
            df = df[df['booking_timestamp'] >= pd.to_datetime(start_date)]
        if end_date:
            df = df[df['booking_timestamp'] <= pd.to_datetime(end_date)]
        
        if len(df) == 0:
            return {'message': 'No reservations found in date range'}
        
        # Generate report
        report = {
            'total_reservations': len(df),
            'confirmed_reservations': len(df[df['status'] == 'Confirmed']),
            'cancelled_reservations': len(df[df['status'] == 'Cancelled']),
            'reservations_by_type': df['reservation_type'].value_counts().to_dict(),
            'reservations_by_location': df['location'].value_counts().to_dict(),
            'average_party_size': df['number_of_people'].mean(),
            'total_revenue': 0,
            'date_range': {
                'start': df['booking_timestamp'].min().strftime('%Y-%m-%d'),
                'end': df['booking_timestamp'].max().strftime('%Y-%m-%d')
            }
        }
        
        # Calculate total revenue
        total_revenue = 0
        for _, row in df.iterrows():
            if 'total_cost' in row and pd.notna(row['total_cost']):
                total_revenue += row['total_cost']
            elif 'estimated_cost' in row and pd.notna(row['estimated_cost']):
                total_revenue += row['estimated_cost']
        
        report['total_revenue'] = total_revenue
        
        return report

# ============================================================================
# DATA ANALYZER - STATISTICAL OPERATIONS
# ============================================================================

class DataAnalyzer:
    """Performs statistical analysis on tourism data"""
    
    def __init__(self, data_dict):
        self.data = data_dict
    
    def calculate_rating_statistics(self, df, location=None):
        """Calculate rating statistics for a dataset"""
        if location:
            df = df[df['location'] == location]
        
        if len(df) == 0:
            return None
        
        stats = {
            'mean': np.mean(df['rating']),
            'median': np.median(df['rating']),
            'std': np.std(df['rating']),
            'min': np.min(df['rating']),
            'max': np.max(df['rating']),
            'count': len(df)
        }
        return stats
    
    def calculate_price_statistics(self, entity_type, location=None):
        """Calculate price statistics"""
        if entity_type == 'restaurants':
            df = self.data['restaurants'].copy()
            price_col = 'avg_cost_per_person'
        elif entity_type == 'hotels':
            df = self.data['hotels'].copy()
            price_col = 'price_per_night'
        else:
            return None
        
        if location:
            df = df[df['location'] == location]
        
        if len(df) == 0:
            return None
        
        stats = {
            'mean': np.mean(df[price_col]),
            'median': np.median(df[price_col]),
            'min': np.min(df[price_col]),
            'max': np.max(df[price_col]),
            'std': np.std(df[price_col]),
            'total_options': len(df)
        }
        return stats
    
    def get_location_summary(self, location):
        """Get comprehensive summary for a location"""
        summary = {
            'location': location,
            'restaurants': len(self.data['restaurants'][self.data['restaurants']['location'] == location]),
            'hotels': len(self.data['hotels'][self.data['hotels']['location'] == location]),
            'attractions': len(self.data['attractions'][self.data['attractions']['location'] == location]),
            'avg_restaurant_rating': None,
            'avg_hotel_rating': None,
            'avg_attraction_rating': None,
            'avg_restaurant_price': None,
            'avg_hotel_price': None
        }
        
        # Calculate averages
        rest_loc = self.data['restaurants'][self.data['restaurants']['location'] == location]
        hotel_loc = self.data['hotels'][self.data['hotels']['location'] == location]
        attr_loc = self.data['attractions'][self.data['attractions']['location'] == location]
        
        if len(rest_loc) > 0:
            summary['avg_restaurant_rating'] = round(np.mean(rest_loc['rating']), 2)
            summary['avg_restaurant_price'] = round(np.mean(rest_loc['avg_cost_per_person']), 0)
        
        if len(hotel_loc) > 0:
            summary['avg_hotel_rating'] = round(np.mean(hotel_loc['rating']), 2)
            summary['avg_hotel_price'] = round(np.mean(hotel_loc['price_per_night']), 0)
        
        if len(attr_loc) > 0:
            summary['avg_attraction_rating'] = round(np.mean(attr_loc['rating']), 2)
        
        return summary
    
    def compare_locations(self):
        """Compare all locations across multiple metrics"""
        comparisons = []
        for location in DataGenerator.LOCATIONS:
            summary = self.get_location_summary(location)
            comparisons.append(summary)
        return pd.DataFrame(comparisons)
    
    def calculate_budget_for_trip(self, location, days=3, restaurant_meals=6, 
                                   hotel_nights=2, attractions=5):
        """Calculate estimated budget for a trip"""
        rest_loc = self.data['restaurants'][self.data['restaurants']['location'] == location]
        hotel_loc = self.data['hotels'][self.data['hotels']['location'] == location]
        attr_loc = self.data['attractions'][self.data['attractions']['location'] == location]
        
        budget = {
            'location': location,
            'days': days,
            'food_cost': 0,
            'accommodation_cost': 0,
            'attractions_cost': 0,
            'total_cost': 0
        }
        
        if len(rest_loc) > 0:
            avg_meal_cost = np.median(rest_loc['avg_cost_per_person'])
            budget['food_cost'] = avg_meal_cost * restaurant_meals
        
        if len(hotel_loc) > 0:
            avg_hotel_cost = np.median(hotel_loc['price_per_night'])
            budget['accommodation_cost'] = avg_hotel_cost * hotel_nights
        
        if len(attr_loc) > 0:
            total_entry = np.sum(attr_loc.nsmallest(attractions, 'entry_fee')['entry_fee'])
            budget['attractions_cost'] = total_entry
        
        budget['total_cost'] = budget['food_cost'] + budget['accommodation_cost'] + budget['attractions_cost']
        
        return budget

# ============================================================================
# VISUALIZATION MODULE
# ============================================================================

class TourismVisualizer:
    """Creates various visualizations for tourism data"""
    
    def __init__(self, data_dict):
        self.data = data_dict
    
    def plot_ratings_comparison(self, entity_type='restaurants'):
        """Bar chart comparing average ratings by location"""
        df = self.data[entity_type]
        
        avg_ratings = df.groupby('location')['rating'].mean().sort_values(ascending=False)
        
        plt.figure(figsize=(12, 6))
        colors = plt.cm.viridis(np.linspace(0, 1, len(avg_ratings)))
        bars = plt.bar(avg_ratings.index, avg_ratings.values, color=colors)
        
        plt.title(f'Average Ratings by Location - {entity_type.title()}', fontsize=16, fontweight='bold')
        plt.xlabel('Location', fontsize=12)
        plt.ylabel('Average Rating', fontsize=12)
        plt.ylim(0, 5)
        plt.xticks(rotation=45, ha='right')
        plt.grid(axis='y', alpha=0.3)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.2f}',
                    ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        plt.show()
    
    def plot_price_distribution(self, entity_type='restaurants'):
        """Histogram showing price distribution"""
        df = self.data[entity_type]
        
        if entity_type == 'restaurants':
            price_col = 'avg_cost_per_person'
            title = 'Restaurant Price Distribution (Per Person)'
            xlabel = 'Average Cost (LKR)'
        else:
            price_col = 'price_per_night'
            title = 'Hotel Price Distribution (Per Night)'
            xlabel = 'Price Per Night (LKR)'
        
        plt.figure(figsize=(12, 6))
        plt.hist(df[price_col], bins=20, color='skyblue', edgecolor='black', alpha=0.7)
        plt.axvline(df[price_col].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: LKR {df[price_col].mean():.0f}')
        plt.axvline(df[price_col].median(), color='green', linestyle='--', linewidth=2, label=f'Median: LKR {df[price_col].median():.0f}')
        
        plt.title(title, fontsize=16, fontweight='bold')
        plt.xlabel(xlabel, fontsize=12)
        plt.ylabel('Frequency', fontsize=12)
        plt.legend()
        plt.grid(axis='y', alpha=0.3)
        plt.tight_layout()
        plt.show()
    
    def plot_entity_count_by_location(self):
        """Pie chart showing distribution of entities across locations"""
        locations = DataGenerator.LOCATIONS
        counts = []
        
        for location in locations:
            total = (len(self.data['restaurants'][self.data['restaurants']['location'] == location]) +
                    len(self.data['hotels'][self.data['hotels']['location'] == location]) +
                    len(self.data['attractions'][self.data['attractions']['location'] == location]))
            counts.append(total)
        
        plt.figure(figsize=(10, 8))
        colors = plt.cm.Set3(np.linspace(0, 1, len(locations)))
        plt.pie(counts, labels=locations, autopct='%1.1f%%', startangle=90, colors=colors)
        plt.title('Distribution of Tourism Entities by Location', fontsize=16, fontweight='bold')
        plt.axis('equal')
        plt.tight_layout()
        plt.show()
    
    def plot_price_vs_rating(self, entity_type='restaurants'):
        """Scatter plot showing price vs rating relationship"""
        df = self.data[entity_type]
        
        if entity_type == 'restaurants':
            price_col = 'avg_cost_per_person'
            xlabel = 'Average Cost Per Person (LKR)'
        else:
            price_col = 'price_per_night'
            xlabel = 'Price Per Night (LKR)'
        
        plt.figure(figsize=(12, 6))
        scatter = plt.scatter(df[price_col], df['rating'], 
                            c=df['rating'], cmap='RdYlGn', 
                            s=100, alpha=0.6, edgecolors='black')
        plt.colorbar(scatter, label='Rating')
        
        # Add trend line
        z = np.polyfit(df[price_col], df['rating'], 1)
        p = np.poly1d(z)
        plt.plot(df[price_col], p(df[price_col]), "r--", alpha=0.8, linewidth=2, label='Trend')
        
        plt.title(f'Price vs Rating Analysis - {entity_type.title()}', fontsize=16, fontweight='bold')
        plt.xlabel(xlabel, fontsize=12)
        plt.ylabel('Rating', fontsize=12)
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.show()
    
    def plot_category_distribution(self, entity_type='attractions'):
        """Bar chart showing category distributions"""
        df = self.data[entity_type]
        
        if entity_type == 'restaurants':
            category_col = 'cuisine'
            title = 'Restaurant Cuisine Distribution'
        elif entity_type == 'attractions':
            category_col = 'category'
            title = 'Attraction Category Distribution'
        else:
            category_col = 'type'
            title = 'Hotel Type Distribution'
        
        category_counts = df[category_col].value_counts()
        
        plt.figure(figsize=(12, 6))
        colors = plt.cm.Paired(np.linspace(0, 1, len(category_counts)))
        bars = plt.barh(category_counts.index, category_counts.values, color=colors)
        
        plt.title(title, fontsize=16, fontweight='bold')
        plt.xlabel('Count', fontsize=12)
        plt.ylabel('Category', fontsize=12)
        plt.grid(axis='x', alpha=0.3)
        
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            plt.text(width, bar.get_y() + bar.get_height()/2.,
                    f'{int(width)}',
                    ha='left', va='center', fontweight='bold')
        
        plt.tight_layout()
        plt.show()
    
    def plot_location_comparison_dashboard(self):
        """Comprehensive dashboard comparing all locations"""
        analyzer = DataAnalyzer(self.data)
        comparison_df = analyzer.compare_locations()
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Sri Lanka Tourism - Location Comparison Dashboard', 
                    fontsize=18, fontweight='bold')
        
        # Plot 1: Number of entities
        ax1 = axes[0, 0]
        x = np.arange(len(comparison_df))
        width = 0.25
        ax1.bar(x - width, comparison_df['restaurants'], width, label='Restaurants', color='skyblue')
        ax1.bar(x, comparison_df['hotels'], width, label='Hotels', color='lightcoral')
        ax1.bar(x + width, comparison_df['attractions'], width, label='Attractions', color='lightgreen')
        ax1.set_xlabel('Location')
        ax1.set_ylabel('Count')
        ax1.set_title('Number of Entities by Location')
        ax1.set_xticks(x)
        ax1.set_xticklabels(comparison_df['location'], rotation=45, ha='right')
        ax1.legend()
        ax1.grid(axis='y', alpha=0.3)
        
        # Plot 2: Average ratings
        ax2 = axes[0, 1]
        valid_data = comparison_df.dropna(subset=['avg_restaurant_rating', 'avg_hotel_rating'])
        x2 = np.arange(len(valid_data))
        width2 = 0.35
        ax2.bar(x2 - width2/2, valid_data['avg_restaurant_rating'], width2, 
               label='Restaurants', color='orange')
        ax2.bar(x2 + width2/2, valid_data['avg_hotel_rating'], width2, 
               label='Hotels', color='purple')
        ax2.set_xlabel('Location')
        ax2.set_ylabel('Average Rating')
        ax2.set_title('Average Ratings by Location')
        ax2.set_xticks(x2)
        ax2.set_xticklabels(valid_data['location'], rotation=45, ha='right')
        ax2.legend()
        ax2.set_ylim(0, 5)
        ax2.grid(axis='y', alpha=0.3)
        
        # Plot 3: Average prices
        ax3 = axes[1, 0]
        valid_price = comparison_df.dropna(subset=['avg_restaurant_price'])
        ax3.barh(valid_price['location'], valid_price['avg_restaurant_price'], color='teal')
        ax3.set_xlabel('Average Restaurant Price (LKR)')
        ax3.set_ylabel('Location')
        ax3.set_title('Average Restaurant Prices by Location')
        ax3.grid(axis='x', alpha=0.3)
        
        # Plot 4: Hotel prices
        ax4 = axes[1, 1]
        valid_hotel_price = comparison_df.dropna(subset=['avg_hotel_price'])
        ax4.barh(valid_hotel_price['location'], valid_hotel_price['avg_hotel_price'], color='coral')
        ax4.set_xlabel('Average Hotel Price per Night (LKR)')
        ax4.set_ylabel('Location')
        ax4.set_title('Average Hotel Prices by Location')
        ax4.grid(axis='x', alpha=0.3)
        
        plt.tight_layout()
        plt.show()

# ============================================================================
# RECOMMENDATION ENGINE - RULE-BASED
# ============================================================================

class RecommendationEngine:
    """Rule-based recommendation system for tourism suggestions"""
    
    def __init__(self, data_dict):
        self.data = data_dict
    
    def recommend_by_budget(self, entity_type, budget, location=None, top_n=5):
        """Recommend entities based on budget constraints"""
        df = self.data[entity_type].copy()
        
        if location:
            df = df[df['location'] == location]
        
        if entity_type == 'restaurants':
            price_col = 'avg_cost_per_person'
        elif entity_type == 'hotels':
            price_col = 'price_per_night'
        else:
            # For attractions, just filter by entry fee
            df = df[df['entry_fee'] <= budget]
            return df.nlargest(top_n, 'rating')[['name', 'location', 'rating', 'entry_fee', 'category']]
        
        # Filter by budget
        df_filtered = df[df[price_col] <= budget]
        
        if len(df_filtered) == 0:
            return f"No {entity_type} found within budget of LKR {budget}"
        
        # Sort by rating and return top N
        result = df_filtered.nlargest(top_n, 'rating')
        
        if entity_type == 'restaurants':
            return result[['name', 'location', 'cuisine', 'rating', price_col]]
        else:
            return result[['name', 'location', 'type', 'rating', price_col]]
    
    def recommend_top_rated(self, entity_type, location=None, min_rating=4.0, top_n=5):
        """Recommend top-rated entities"""
        df = self.data[entity_type].copy()
        
        if location:
            df = df[df['location'] == location]
        
        df_filtered = df[df['rating'] >= min_rating]
        
        if len(df_filtered) == 0:
            return f"No {entity_type} found with rating >= {min_rating}"
        
        return df_filtered.nlargest(top_n, 'rating')
    
    def recommend_by_facility(self, facilities_required, location=None, top_n=5):
        """Recommend hotels based on required facilities"""
        df = self.data['hotels'].copy()
        
        if location:
            df = df[df['location'] == location]
        
        # Filter hotels that have all required facilities
        def has_all_facilities(hotel_facilities):
            hotel_fac_list = hotel_facilities.split(', ') if isinstance(hotel_facilities, str) else hotel_facilities
            return all(fac in hotel_fac_list for fac in facilities_required)
        
        df['has_facilities'] = df['facilities'].apply(has_all_facilities)
        df_filtered = df[df['has_facilities']]
        
        if len(df_filtered) == 0:
            return f"No hotels found with facilities: {', '.join(facilities_required)}"
        
        return df_filtered.nlargest(top_n, 'rating')[['name', 'location', 'rating', 
                                                        'price_per_night', 'facilities']]
    
    def recommend_by_cuisine(self, cuisine, location=None, top_n=5):
        """Recommend restaurants by cuisine type"""
        df = self.data['restaurants'].copy()
        
        if location:
            df = df[df['location'] == location]
        
        # Case-insensitive search for cuisine
        df_filtered = df[df['cuisine'].str.contains(cuisine, case=False, na=False)]
        
        if len(df_filtered) == 0:
            return f"No restaurants found with cuisine: {cuisine}"
        
        return df_filtered.nlargest(top_n, 'rating')[['name', 'location', 'cuisine', 
                                                        'rating', 'avg_cost_per_person']]
    
    def find_emergency_services(self, location, service_type=None):
        """Find emergency services in a location"""
        df = self.data['emergency'].copy()
        df = df[df['location'] == location]
        
        if service_type:
            df = df[df['service_type'].str.contains(service_type, case=False, na=False)]
        
        return df[['name', 'service_type', 'contact', 'emergency_number']]
    
    def recommend_itinerary(self, location, budget, days=3):
        """Generate a complete itinerary recommendation"""
        analyzer = DataAnalyzer(self.data)
        trip_budget = analyzer.calculate_budget_for_trip(location, days=days)
        
        if trip_budget['total_cost'] > budget:
            return {
                'status': 'Over Budget',
                'estimated_cost': trip_budget['total_cost'],
                'budget': budget,
                'message': f"Estimated cost (LKR {trip_budget['total_cost']:.0f}) exceeds your budget (LKR {budget})"
            }
        
        itinerary = {
            'location': location,
            'days': days,
            'budget': budget,
            'estimated_cost': trip_budget['total_cost'],
            'recommended_hotels': self.recommend_top_rated('hotels', location, top_n=3),
            'recommended_restaurants': self.recommend_top_rated('restaurants', location, top_n=5),
            'recommended_attractions': self.recommend_top_rated('attractions', location, top_n=5),
            'budget_breakdown': trip_budget
        }
        
        return itinerary

# ============================================================================
# MAIN SYSTEM CLASS
# ============================================================================

class SriLankaTourismAssistant:
    """Main system class integrating all components"""
    
    def __init__(self):
        print("🇱🇰 Initializing Sri Lanka Tourism Assistant...")
        print("📊 Generating synthetic data...")
        
        # Generate data
        self.data = {
            'restaurants': DataGenerator.generate_restaurants(),
            'hotels': DataGenerator.generate_hotels(),
            'attractions': DataGenerator.generate_attractions(),
            'emergency': DataGenerator.generate_emergency_services()
        }
        
        # Initialize components
        self.analyzer = DataAnalyzer(self.data)
        self.visualizer = TourismVisualizer(self.data)
        self.recommender = RecommendationEngine(self.data)
        self.reservation_manager = ReservationManager()
        
        print(f"✅ System initialized successfully!")
        print(f"📍 Locations: {', '.join(DataGenerator.LOCATIONS)}")
        print(f"🍽️  Restaurants: {len(self.data['restaurants'])}")
        print(f"🏨 Hotels: {len(self.data['hotels'])}")
        print(f"🎯 Attractions: {len(self.data['attractions'])}")
        print(f"🚨 Emergency Services: {len(self.data['emergency'])}")
        print("\n" + "="*80 + "\n")
    
    def display_data_summary(self):
        """Display comprehensive data summary"""
        print("📊 DATA SUMMARY")
        print("="*80)
        
        for entity_type in ['restaurants', 'hotels', 'attractions']:
            print(f"\n{entity_type.upper()}:")
            print(self.data[entity_type].head())
            print(f"\nShape: {self.data[entity_type].shape}")
    
    def get_location_info(self, location):
        """Get detailed information for a specific location"""
        summary = self.analyzer.get_location_summary(location)
        
        print(f"\n📍 LOCATION SUMMARY: {location}")
        print("="*80)
        print(f"Restaurants: {summary['restaurants']}")
        print(f"Hotels: {summary['hotels']}")
        print(f"Attractions: {summary['attractions']}")
        print(f"\nAverage Restaurant Rating: {summary['avg_restaurant_rating']}")
        print(f"Average Hotel Rating: {summary['avg_hotel_rating']}")
        print(f"Average Attraction Rating: {summary['avg_attraction_rating']}")
        print(f"\nAverage Restaurant Price: LKR {summary['avg_restaurant_price']}")
        print(f"Average Hotel Price: LKR {summary['avg_hotel_price']}")
        
        return summary
    
    def search_by_criteria(self, entity_type, location=None, min_rating=None, 
                          max_price=None, search_term=None):
        """Search entities by various criteria"""
        df = self.data[entity_type].copy()
        
        # Apply filters
        if location:
            df = df[df['location'] == location]
        
        if min_rating:
            df = df[df['rating'] >= min_rating]
        
        if max_price:
            if entity_type == 'restaurants':
                df = df[df['avg_cost_per_person'] <= max_price]
            elif entity_type == 'hotels':
                df = df[df['price_per_night'] <= max_price]
        
        if search_term:
            df = df[df['name'].str.contains(search_term, case=False, na=False)]
        
        return df
    
    def export_data_to_csv(self, folder_path='tourism_data'):
        """Export all data to CSV files"""
        import os
        
        try:
            # Create folder if it doesn't exist
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)
            
            # Export each dataset
            self.data['restaurants'].to_csv(f'{folder_path}/restaurants.csv', index=False)
            self.data['hotels'].to_csv(f'{folder_path}/hotels.csv', index=False)
            self.data['attractions'].to_csv(f'{folder_path}/attractions.csv', index=False)
            self.data['emergency'].to_csv(f'{folder_path}/emergency_services.csv', index=False)
            
            print(f"✅ Data exported successfully to '{folder_path}/' folder!")
            print(f"   - restaurants.csv ({len(self.data['restaurants'])} records)")
            print(f"   - hotels.csv ({len(self.data['hotels'])} records)")
            print(f"   - attractions.csv ({len(self.data['attractions'])} records)")
            print(f"   - emergency_services.csv ({len(self.data['emergency'])} records)")
            
            return True
        except Exception as e:
            print(f"❌ Error exporting data: {e}")
            return False
    
    def load_data_from_csv(self, folder_path='tourism_data'):
        """Load data from CSV files"""
        import os
        
        try:
            if not os.path.exists(folder_path):
                print(f"❌ Folder '{folder_path}' not found!")
                return False
            
            # Load each dataset
            self.data['restaurants'] = pd.read_csv(f'{folder_path}/restaurants.csv')
            self.data['hotels'] = pd.read_csv(f'{folder_path}/hotels.csv')
            self.data['attractions'] = pd.read_csv(f'{folder_path}/attractions.csv')
            self.data['emergency'] = pd.read_csv(f'{folder_path}/emergency_services.csv')
            
            # Reinitialize components with new data
            self.analyzer = DataAnalyzer(self.data)
            self.visualizer = TourismVisualizer(self.data)
            self.recommender = RecommendationEngine(self.data)
            
            print(f"✅ Data loaded successfully from '{folder_path}/' folder!")
            return True
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            return False
    
    def generate_full_report(self, location):
        """Generate a comprehensive report for a location"""
        print(f"\n{'='*80}")
        print(f"🌟 COMPREHENSIVE TOURISM REPORT: {location}")
        print(f"{'='*80}\n")
        
        # Location summary
        summary = self.get_location_info(location)
        
        # Top recommendations
        print(f"\n🏆 TOP RECOMMENDATIONS")
        print("-"*80)
        
        print(f"\n🍽️  Top 3 Restaurants:")
        top_rest = self.recommender.recommend_top_rated('restaurants', location, top_n=3)
        print(top_rest[['name', 'cuisine', 'rating', 'avg_cost_per_person']])
        
        print(f"\n🏨 Top 3 Hotels:")
        top_hotels = self.recommender.recommend_top_rated('hotels', location, top_n=3)
        print(top_hotels[['name', 'type', 'rating', 'price_per_night']])
        
        print(f"\n🎯 Top 3 Attractions:")
        top_attr = self.recommender.recommend_top_rated('attractions', location, top_n=3)
        print(top_attr[['name', 'category', 'rating', 'entry_fee']])
        
        # Budget estimation
        print(f"\n💰 BUDGET ESTIMATION (3-day trip)")
        print("-"*80)
        budget = self.analyzer.calculate_budget_for_trip(location, days=3)
        print(f"Food Cost: LKR {budget['food_cost']:.0f}")
        print(f"Accommodation Cost: LKR {budget['accommodation_cost']:.0f}")
        print(f"Attractions Cost: LKR {budget['attractions_cost']:.0f}")
        print(f"TOTAL ESTIMATED COST: LKR {budget['total_cost']:.0f}")
        
        print(f"\n{'='*80}\n")
    
    def make_restaurant_reservation(self, customer_name, customer_email, customer_phone,
                                   restaurant_id, reservation_date, reservation_time,
                                   number_of_people, special_requests=""):
        """Make a restaurant reservation"""
        # Find restaurant details
        restaurant = self.data['restaurants'][self.data['restaurants']['id'] == restaurant_id]
        if len(restaurant) == 0:
            return {'success': False, 'message': 'Restaurant not found'}
        
        restaurant_info = restaurant.iloc[0]
        
        # Create reservation
        reservation = RestaurantReservation(
            customer_name=customer_name,
            customer_email=customer_email,
            customer_phone=customer_phone,
            entity_id=restaurant_id,
            entity_name=restaurant_info['name'],
            location=restaurant_info['location'],
            reservation_date=reservation_date,
            number_of_people=number_of_people,
            reservation_time=reservation_time,
            cuisine_type=restaurant_info['cuisine'],
            special_requests=special_requests
        )
        
        return self.reservation_manager.make_reservation(reservation)
    
    def make_hotel_reservation(self, customer_name, customer_email, customer_phone,
                              hotel_id, check_in_date, check_out_date,
                              number_of_people, room_type, number_of_rooms,
                              special_requests=""):
        """Make a hotel reservation"""
        # Find hotel details
        hotel = self.data['hotels'][self.data['hotels']['id'] == hotel_id]
        if len(hotel) == 0:
            return {'success': False, 'message': 'Hotel not found'}
        
        hotel_info = hotel.iloc[0]
        
        # Create reservation
        reservation = HotelReservation(
            customer_name=customer_name,
            customer_email=customer_email,
            customer_phone=customer_phone,
            entity_id=hotel_id,
            entity_name=hotel_info['name'],
            location=hotel_info['location'],
            check_in_date=check_in_date,
            check_out_date=check_out_date,
            number_of_people=number_of_people,
            room_type=room_type,
            number_of_rooms=number_of_rooms,
            special_requests=special_requests
        )
        
        return self.reservation_manager.make_reservation(reservation)
    
    def make_attraction_reservation(self, customer_name, customer_email, customer_phone,
                                   attraction_id, visit_date, visit_time,
                                   number_of_people, special_requests=""):
        """Make an attraction reservation"""
        # Find attraction details
        attraction = self.data['attractions'][self.data['attractions']['id'] == attraction_id]
        if len(attraction) == 0:
            return {'success': False, 'message': 'Attraction not found'}
        
        attraction_info = attraction.iloc[0]
        
        # Create reservation
        reservation = AttractionReservation(
            customer_name=customer_name,
            customer_email=customer_email,
            customer_phone=customer_phone,
            entity_id=attraction_id,
            entity_name=attraction_info['name'],
            location=attraction_info['location'],
            visit_date=visit_date,
            number_of_people=number_of_people,
            visit_time=visit_time,
            category=attraction_info['category'],
            special_requests=special_requests
        )
        
        return self.reservation_manager.make_reservation(reservation)
    
    def get_my_reservations(self, customer_email):
        """Get all reservations for a customer"""
        return self.reservation_manager.get_reservations_by_customer(customer_email)
    
    def cancel_my_reservation(self, reservation_id):
        """Cancel a reservation"""
        return self.reservation_manager.cancel_reservation(reservation_id)
    
    def get_reservation_details(self, reservation_id):
        """Get details of a specific reservation"""
        return self.reservation_manager.get_reservation_by_id(reservation_id)
    
    def get_booking_dashboard(self):
        """Get comprehensive booking statistics for dashboard"""
        stats = self.reservation_manager.get_booking_statistics()
        customer_data = self.reservation_manager.get_customer_data()
        
        dashboard = {
            'booking_stats': stats,
            'total_customers': len(customer_data),
            'top_customers': customer_data.nlargest(5, 'total_spent')[['customer_name', 'total_bookings', 'total_spent']].to_dict('records') if len(customer_data) > 0 else [],
            'recent_reservations': self.reservation_manager.get_all_reservations()[-10:] if len(self.reservation_manager.get_all_reservations()) > 0 else []
        }
        
        return dashboard

# ============================================================================
# DEMO / MAIN EXECUTION
# ============================================================================

def run_demo():
    """Run comprehensive demo of the system"""
    
    # Initialize system
    system = SriLankaTourismAssistant()
    
    # 1. Display data summary
    print("\n1️⃣ DATA OVERVIEW")
    print("="*80)
    system.display_data_summary()
    
    # 2. Location analysis
    print("\n\n2️⃣ LOCATION ANALYSIS")
    print("="*80)
    system.get_location_info('Kandy')
    system.get_location_info('Ella')
    
    # 3. Statistical analysis
    print("\n\n3️⃣ STATISTICAL ANALYSIS")
    print("="*80)
    
    print("\nRestaurant Rating Statistics (All Locations):")
    rest_stats = system.analyzer.calculate_rating_statistics(system.data['restaurants'])
    for key, value in rest_stats.items():
        print(f"{key.capitalize()}: {value:.2f}")
    
    print("\nHotel Price Statistics (All Locations):")
    price_stats = system.analyzer.calculate_price_statistics('hotels')
    print(f"Average Price: LKR {price_stats['mean']:.0f}")
    print(f"Median Price: LKR {price_stats['median']:.0f}")
    print(f"Price Range: LKR {price_stats['min']:.0f} - LKR {price_stats['max']:.0f}")
    
    # 4. Recommendations
    print("\n\n4️⃣ RECOMMENDATIONS")
    print("="*80)
    
    print("\nBudget Restaurants (< LKR 2000) in Kandy:")
    budget_rest = system.recommender.recommend_by_budget('restaurants', budget=2000, 
                                                         location='Kandy', top_n=3)
    print(budget_rest)
    
    print("\n\nLuxury Hotels with Pool and Spa:")
    luxury_hotels = system.recommender.recommend_by_facility(['Pool', 'Spa'], top_n=5)
    print(luxury_hotels)
    
    print("\n\nSri Lankan Cuisine Restaurants:")
    sri_lankan = system.recommender.recommend_by_cuisine('Sri Lankan', top_n=3)
    print(sri_lankan)
    
    print("\n\nEmergency Services in Colombo:")
    emergency = system.recommender.find_emergency_services('Colombo')
    print(emergency)
    
    # 5. Complete itinerary
    print("\n\n5️⃣ ITINERARY GENERATION")
    print("="*80)
    
    # Test with a budget that should work
    itinerary = system.recommender.recommend_itinerary('Ella', budget=100000, days=3)
    
    if 'status' in itinerary and itinerary['status'] == 'Over Budget':
        print(f"\n⚠️  {itinerary['message']}")
        print(f"Estimated Cost: LKR {itinerary['estimated_cost']:.0f}")
        print(f"Your Budget: LKR {itinerary['budget']}")
    else:
        print(f"\n✅ Itinerary for {itinerary['location']} ({itinerary['days']} days)")
        print(f"Budget: LKR {itinerary['budget']}")
        print(f"Estimated Cost: LKR {itinerary['estimated_cost']:.0f}")
        print(f"\n💰 Budget Breakdown:")
        print(f"  Food: LKR {itinerary['budget_breakdown']['food_cost']:.0f}")
        print(f"  Accommodation: LKR {itinerary['budget_breakdown']['accommodation_cost']:.0f}")
        print(f"  Attractions: LKR {itinerary['budget_breakdown']['attractions_cost']:.0f}")
        print(f"\n🏨 Top Recommended Hotels:")
        print(itinerary['recommended_hotels'][['name', 'rating', 'price_per_night']].head(3).to_string(index=False))
    
    # 6. Visualizations
    print("\n\n6️⃣ DATA VISUALIZATIONS")
    print("="*80)
    print("Generating visualizations...\n")
    
    try:
        # Plot 1: Ratings comparison
        print("📊 Chart 1: Ratings Comparison by Location")
        system.visualizer.plot_ratings_comparison('restaurants')
        
        # Plot 2: Price distribution
        print("\n📊 Chart 2: Hotel Price Distribution")
        system.visualizer.plot_price_distribution('hotels')
        
        # Plot 3: Entity distribution
        print("\n📊 Chart 3: Entity Distribution Across Locations")
        system.visualizer.plot_entity_count_by_location()
        
        # Plot 4: Price vs Rating
        print("\n📊 Chart 4: Price vs Rating Analysis")
        system.visualizer.plot_price_vs_rating('restaurants')
        
        # Plot 5: Category distribution
        print("\n📊 Chart 5: Attraction Category Distribution")
        system.visualizer.plot_category_distribution('attractions')
        
        # Plot 6: Comparison dashboard
        print("\n📊 Chart 6: Comprehensive Location Comparison Dashboard")
        system.visualizer.plot_location_comparison_dashboard()
        
        print("\n✅ All visualizations generated successfully!")
    except Exception as e:
        print(f"⚠️  Error generating visualizations: {e}")
        print("Continuing with demo...")
    
    # 7. Full report
    print("\n\n7️⃣ COMPREHENSIVE REPORT")
    print("="*80)
    system.generate_full_report('Sigiriya')
    
    # 8. Data Export/Import Demo
    print("\n\n8️⃣ DATA EXPORT/IMPORT")
    print("="*80)
    print("\n📤 Exporting data to CSV files...")
    system.export_data_to_csv()
    
    print("\n📥 Data can be imported back using:")
    print("system.load_data_from_csv('tourism_data')")
    
    print("\n" + "="*80)
    print("✅ DEMO COMPLETED SUCCESSFULLY!")
    print("="*80)
    print("\n🎉 All features demonstrated:")
    print("  ✓ OOP with inheritance (4-level hierarchy)")
    print("  ✓ Data generation and handling")
    print("  ✓ Statistical analysis (NumPy/Pandas)")
    print("  ✓ 6 types of visualizations")
    print("  ✓ Rule-based recommendation engine")
    print("  ✓ Budget optimization")
    print("  ✓ File I/O (CSV export/import)")
    print("  ✓ Comprehensive reporting")
    print("\n💡 You can now:")
    print("  • Customize the data in the CSV files")
    print("  • Add real Sri Lankan tourism data")
    print("  • Extend with more features")
    print("  • Create a user interface")
    print("="*80)

# ============================================================================
# RUN THE DEMO
# ============================================================================

if __name__ == "__main__":
    run_demo()

# ============================================================================
# INTERACTIVE HELPER FUNCTIONS (for easy testing after demo)
# ============================================================================

def quick_start():
    """Quick start - creates a system instance for interactive use"""
    print("🚀 Creating tourism system for interactive use...")
    system = SriLankaTourismAssistant()
    print("\n✅ System ready! Use the following commands:")
    print("  • system.get_location_info('Kandy')")
    print("  • system.recommender.recommend_by_budget('restaurants', 2000, 'Ella')")
    print("  • system.visualizer.plot_ratings_comparison('hotels')")
    print("  • system.generate_full_report('Colombo')")
    print("  • system.export_data_to_csv()")
    return system

# Uncomment below to run in interactive mode instead of demo:
# system = quick_start()