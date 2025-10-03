import os
import json
import re
import sys
from datetime import datetime, timedelta
from uuid import uuid4
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

class TerminalUI:
    """Terminal-based user interface for the tourism system"""
    
    def __init__(self):
        self.clear_screen()
        print("=" * 80)
        print("🇱🇰 SRI LANKA TOURISM ASSISTANT 🇱🇰".center(80))
        print("=" * 80)
        print("Initializing system...")
        
        # Initialize data and reservation manager
        self.data_generator = DataGenerator()
        self.data = self.load_data()
        self.reservation_manager = SimpleReservationManager()
        
        print("✅ System initialized successfully!")
        self.pause()
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def pause(self):
        """Pause and wait for user input"""
        input("\nPress Enter to continue...")
    
    def get_user_choice(self, prompt, options):
        """Get user choice from a list of options"""
        while True:
            print(f"\n{prompt}")
            for i, option in enumerate(options, 1):
                print(f"{i}. {option}")
            
            try:
                choice = int(input("\nEnter your choice: "))
                if 1 <= choice <= len(options):
                    return choice - 1
                else:
                    print(f"❌ Invalid choice. Please enter a number between 1 and {len(options)}")
            except ValueError:
                print("❌ Invalid input. Please enter a number.")
    
    def display_header(self, title):
        """Display section header"""
        self.clear_screen()
        print("=" * 80)
        print(f"{title}".center(80))
        print("=" * 80)
    
    def load_data(self):
        """Load tourism data"""
        return {
            'restaurants': self.data_generator.generate_restaurants(),
            'hotels': self.data_generator.generate_hotels(),
            'attractions': self.data_generator.generate_attractions(),
            'emergency': self.data_generator.generate_emergency_services()
        }
    
    def run(self):
        """Main application loop"""
        while True:
            self.display_main_menu()
            choice = self.get_main_menu_choice()
            
            if choice == 0:  # Recommendations
                self.show_recommendations()
            elif choice == 1:  # Search & Filter
                self.show_search_filter()
            elif choice == 2:  # Make Reservation
                self.make_reservation()
            elif choice == 3:  # My Bookings
                self.show_bookings()
            elif choice == 4:  # Budget Planner
                self.budget_planner()
            elif choice == 5:  # Analytics
                self.show_analytics()
            elif choice == 6:  # Emergency Services
                self.show_emergency_services()
            elif choice == 7:  # About
                self.show_about()
            elif choice == 8:  # Exit
                self.display_header("Thank You!")
                print("Thank you for using Sri Lanka Tourism Assistant!")
                print("Have a wonderful trip! 🇱🇰")
                break
    
    def display_main_menu(self):
        """Display main menu"""
        self.display_header("MAIN MENU")
        print("What would you like to do today?")
    
    def get_main_menu_choice(self):
        """Get main menu choice"""
        options = [
            "💡 Get Recommendations",
            "🔍 Search & Filter",
            "📝 Make Reservation",
            "🎫 My Bookings",
            "💰 Budget Planner",
            "📊 Analytics",
            "🚨 Emergency Services",
            "ℹ️ About",
            "🚪 Exit"
        ]
        return self.get_user_choice("Please select an option:", options)
    
    def show_recommendations(self):
        """Show recommendations page"""
        self.display_header("SMART RECOMMENDATIONS")
        
        print("Let's find the perfect places for your Sri Lankan adventure!")
        print("\nFirst, tell us your preferences:")
        
        # Get preferences
        locations = ["Any"] + DataGenerator.LOCATIONS
        pref_location_idx = self.get_user_choice("Preferred Location:", locations)
        pref_location = locations[pref_location_idx]
        
        budget = self.get_number_input("Budget per Person/Night (LKR)", 1000, 100000, 10000)
        min_rating = self.get_float_input("Minimum Acceptable Rating (0-5)", 0.0, 5.0, 4.0)
        top_n = self.get_number_input("Number of Recommendations", 3, 10, 5)
        
        # Show recommendations for each category
        categories = ["🍽️ Restaurants", "🏨 Hotels", "🎯 Attractions"]
        category_idx = self.get_user_choice("\nWhat would you like recommendations for?", categories)
        
        if category_idx == 0:  # Restaurants
            self.show_restaurant_recommendations(pref_location, budget, min_rating, top_n)
        elif category_idx == 1:  # Hotels
            self.show_hotel_recommendations(pref_location, budget, min_rating, top_n)
        else:  # Attractions
            self.show_attraction_recommendations(pref_location, min_rating, top_n)
        
        self.pause()
    
    def show_restaurant_recommendations(self, location, budget, min_rating, top_n):
        """Show restaurant recommendations"""
        print(f"\n{'='*60}")
        print("🍽️ RECOMMENDED RESTAURANTS")
        print(f"{'='*60}")
        
        rest_df = self.data['restaurants'].copy()
        if location != "Any":
            rest_df = rest_df[rest_df['location'] == location]
        
        rest_df = rest_df[rest_df['rating'] >= min_rating]
        rest_df = rest_df[rest_df['avg_cost_per_person'] <= budget]
        
        if len(rest_df) > 0:
            recommended = rest_df.nlargest(top_n, 'rating')
            
            for idx, (_, row) in enumerate(recommended.iterrows(), 1):
                print(f"\n{idx}. {row['name']}")
                print(f"   📍 Location: {row['location']}")
                print(f"   ⭐ Rating: {row['rating']}")
                print(f"   🍽️ Cuisine: {row['cuisine']}")
                print(f"   💰 Cost: LKR {row['avg_cost_per_person']}/person")
                print(f"   💳 Price Range: {row['price_range']}")
                print("-" * 50)
        else:
            print("❌ No restaurants match your criteria. Try adjusting your preferences.")
    
    def show_hotel_recommendations(self, location, budget, min_rating, top_n):
        """Show hotel recommendations"""
        print(f"\n{'='*60}")
        print("🏨 RECOMMENDED HOTELS")
        print(f"{'='*60}")
        
        hotel_df = self.data['hotels'].copy()
        if location != "Any":
            hotel_df = hotel_df[hotel_df['location'] == location]
        
        hotel_df = hotel_df[hotel_df['rating'] >= min_rating]
        hotel_df = hotel_df[hotel_df['price_per_night'] <= budget]
        
        if len(hotel_df) > 0:
            recommended = hotel_df.nlargest(top_n, 'rating')
            
            for idx, (_, row) in enumerate(recommended.iterrows(), 1):
                print(f"\n{idx}. {row['name']}")
                print(f"   📍 Location: {row['location']}")
                print(f"   ⭐ Rating: {row['rating']}")
                print(f"   🌟 Stars: {'⭐' * row['star_rating']}")
                print(f"   🏨 Type: {row['type']}")
                print(f"   💰 Price: LKR {row['price_per_night']}/night")
                print(f"   🎯 Facilities: {row['facilities']}")
                print("-" * 50)
        else:
            print("❌ No hotels match your criteria. Try adjusting your preferences.")
    
    def show_attraction_recommendations(self, location, min_rating, top_n):
        """Show attraction recommendations"""
        print(f"\n{'='*60}")
        print("🎯 RECOMMENDED ATTRACTIONS")
        print(f"{'='*60}")
        
        attr_df = self.data['attractions'].copy()
        if location != "Any":
            attr_df = attr_df[attr_df['location'] == location]
        
        attr_df = attr_df[attr_df['rating'] >= min_rating]
        
        if len(attr_df) > 0:
            recommended = attr_df.nlargest(top_n, 'rating')
            
            for idx, (_, row) in enumerate(recommended.iterrows(), 1):
                entry_fee = "Free" if row['entry_fee'] == 0 else f"LKR {row['entry_fee']}"
                print(f"\n{idx}. {row['name']}")
                print(f"   📍 Location: {row['location']}")
                print(f"   ⭐ Rating: {row['rating']}")
                print(f"   🎨 Category: {row['category']}")
                print(f"   💰 Entry Fee: {entry_fee}")
                print(f"   ⏰ Duration: {row['visit_duration_hours']} hours")
                print(f"   🕐 Best Time: {row['best_time']}")
                print("-" * 50)
        else:
            print("❌ No attractions match your criteria. Try adjusting your preferences.")
    
    def show_search_filter(self):
        """Show search and filter functionality"""
        self.display_header("SEARCH & FILTER")
        
        # Select entity type
        entities = ["Restaurants", "Hotels", "Attractions"]
        entity_idx = self.get_user_choice("Search in:", entities)
        entity_type = entities[entity_idx]
        
        # Get search term
        search_term = input("\n🔎 Search by name (or press Enter to skip): ").strip()
        
        # Get filters
        locations = ["All"] + DataGenerator.LOCATIONS
        location_idx = self.get_user_choice("Filter by Location:", locations)
        location_filter = locations[location_idx]
        
        min_rating = self.get_float_input("Minimum Rating (0-5)", 0.0, 5.0, 3.5)
        
        # Get data and apply filters
        if entity_type == "Restaurants":
            df = self.data['restaurants'].copy()
            self.filter_restaurants(df, search_term, location_filter, min_rating)
        elif entity_type == "Hotels":
            df = self.data['hotels'].copy()
            self.filter_hotels(df, search_term, location_filter, min_rating)
        else:
            df = self.data['attractions'].copy()
            self.filter_attractions(df, search_term, location_filter, min_rating)
        
        self.pause()
    
    def filter_restaurants(self, df, search_term, location_filter, min_rating):
        """Filter and display restaurants"""
        # Apply filters
        if search_term:
            df = df[df['name'].str.contains(search_term, case=False, na=False)]
        if location_filter != "All":
            df = df[df['location'] == location_filter]
        df = df[df['rating'] >= min_rating]
        
        # Additional filters
        max_price = self.get_number_input("Max Price per Person (LKR, 0 for no limit)", 0, 10000, 0)
        if max_price > 0:
            df = df[df['avg_cost_per_person'] <= max_price]
        
        # Display results
        self.display_search_results(df, "Restaurants")
    
    def filter_hotels(self, df, search_term, location_filter, min_rating):
        """Filter and display hotels"""
        # Apply filters
        if search_term:
            df = df[df['name'].str.contains(search_term, case=False, na=False)]
        if location_filter != "All":
            df = df[df['location'] == location_filter]
        df = df[df['rating'] >= min_rating]
        
        # Additional filters
        max_price = self.get_number_input("Max Price per Night (LKR, 0 for no limit)", 0, 100000, 0)
        if max_price > 0:
            df = df[df['price_per_night'] <= max_price]
        
        # Display results
        self.display_search_results(df, "Hotels")
    
    def filter_attractions(self, df, search_term, location_filter, min_rating):
        """Filter and display attractions"""
        # Apply filters
        if search_term:
            df = df[df['name'].str.contains(search_term, case=False, na=False)]
        if location_filter != "All":
            df = df[df['location'] == location_filter]
        df = df[df['rating'] >= min_rating]
        
        # Additional filters
        max_fee = self.get_number_input("Max Entry Fee (LKR, 0 for no limit)", 0, 5000, 0)
        if max_fee > 0:
            df = df[df['entry_fee'] <= max_fee]
        
        # Display results
        self.display_search_results(df, "Attractions")
    
    def display_search_results(self, df, entity_type):
        """Display search results"""
        print(f"\n📊 Results: {len(df)} {entity_type} Found")
        print("=" * 80)
        
        if len(df) > 0:
            for idx, (_, row) in enumerate(df.iterrows(), 1):
                print(f"\n{idx}. {row['name']}")
                print(f"   📍 Location: {row['location']}")
                print(f"   ⭐ Rating: {row['rating']}")
                
                if entity_type == "Restaurants":
                    print(f"   🍽️ Cuisine: {row['cuisine']}")
                    print(f"   💰 Cost: LKR {row['avg_cost_per_person']}/person")
                elif entity_type == "Hotels":
                    print(f"   🏨 Type: {row['type']}")
                    print(f"   🌟 Stars: {'⭐' * row['star_rating']}")
                    print(f"   💰 Price: LKR {row['price_per_night']}/night")
                else:  # Attractions
                    entry_fee = "Free" if row['entry_fee'] == 0 else f"LKR {row['entry_fee']}"
                    print(f"   🎨 Category: {row['category']}")
                    print(f"   💰 Entry Fee: {entry_fee}")
                    print(f"   ⏰ Duration: {row['visit_duration_hours']} hours")
                
                print("-" * 50)
        else:
            print("❌ No results found matching your criteria.")
    
    def make_reservation(self):
        """Make a reservation"""
        self.display_header("MAKE RESERVATION")
        
        print("Let's book your perfect Sri Lankan experience!")
        
        # Get reservation type
        reservation_types = ["🍽️ Restaurant", "🏨 Hotel", "🎯 Attraction"]
        type_idx = self.get_user_choice("What would you like to book?", reservation_types)
        
        # Get customer information
        print("\n👤 Customer Information")
        print("-" * 30)
        
        customer_name = self.get_validated_input("Full Name", self.validate_name, "Please enter a valid name")
        customer_email = self.get_validated_input("Email Address", self.validate_email, "Please enter a valid email")
        customer_phone = self.get_validated_input("Phone Number", self.validate_phone, "Please enter a valid Sri Lankan phone number")
        number_of_people = self.get_number_input("Number of People", 1, 20, 2)
        
        # Process reservation based on type
        if type_idx == 0:  # Restaurant
            self.make_restaurant_reservation(customer_name, customer_email, customer_phone, number_of_people)
        elif type_idx == 1:  # Hotel
            self.make_hotel_reservation(customer_name, customer_email, customer_phone, number_of_people)
        else:  # Attraction
            self.make_attraction_reservation(customer_name, customer_email, customer_phone, number_of_people)
        
        self.pause()
    
    def make_restaurant_reservation(self, name, email, phone, people):
        """Make restaurant reservation"""
        print("\n🍽️ Restaurant Reservation")
        print("-" * 40)
        
        # Select location and restaurant
        location_idx = self.get_user_choice("Select Location:", DataGenerator.LOCATIONS)
        selected_location = DataGenerator.LOCATIONS[location_idx]
        
        location_restaurants = self.data['restaurants'][self.data['restaurants']['location'] == selected_location]
        
        if len(location_restaurants) == 0:
            print("❌ No restaurants found in this location")
            return
        
        restaurant_options = []
        for _, row in location_restaurants.iterrows():
            restaurant_options.append(f"{row['name']} - {row['cuisine']} (⭐{row['rating']}) - LKR {row['avg_cost_per_person']}/person")
        
        rest_idx = self.get_user_choice("Select Restaurant:", restaurant_options)
        restaurant_info = location_restaurants.iloc[rest_idx]
        
        # Get reservation details
        print(f"\nBooking for: {restaurant_info['name']}")
        reservation_date = self.get_date_input("Reservation Date")
        
        time_options = ["6:00 PM", "6:30 PM", "7:00 PM", "7:30 PM", "8:00 PM", "8:30 PM"]
        time_idx = self.get_user_choice("Preferred Time:", time_options)
        reservation_time = time_options[time_idx]
        
        special_requests = input("Special Requests (optional): ").strip()
        
        # Calculate cost and confirm
        estimated_cost = restaurant_info['avg_cost_per_person'] * people
        
        print(f"\n📋 Reservation Summary")
        print("-" * 30)
        print(f"Restaurant: {restaurant_info['name']}")
        print(f"Location: {selected_location}")
        print(f"Date: {reservation_date}")
        print(f"Time: {reservation_time}")
        print(f"Party Size: {people} people")
        print(f"Estimated Cost: LKR {estimated_cost:,}")
        
        if self.confirm_booking():
            reservation_data = {
                'type': 'Restaurant',
                'name': name,
                'email': email.lower(),
                'phone': phone,
                'people': people,
                'restaurant': restaurant_info['name'],
                'location': selected_location,
                'date': reservation_date,
                'time': reservation_time,
                'requests': special_requests,
                'estimated_cost': estimated_cost
            }
            
            result = self.reservation_manager.make_reservation(reservation_data)
            
            if result['success']:
                print(f"\n✅ Reservation confirmed! Your booking ID is: {result['id']}")
                print(f"📧 You can find your booking later using email: {email.lower()}")
            else:
                print(f"❌ Error making reservation: {result.get('error', 'Unknown error')}")
    
    def make_hotel_reservation(self, name, email, phone, people):
        """Make hotel reservation"""
        print("\n🏨 Hotel Reservation")
        print("-" * 40)
        
        # Select location and hotel
        location_idx = self.get_user_choice("Select Location:", DataGenerator.LOCATIONS)
        selected_location = DataGenerator.LOCATIONS[location_idx]
        
        location_hotels = self.data['hotels'][self.data['hotels']['location'] == selected_location]
        
        if len(location_hotels) == 0:
            print("❌ No hotels found in this location")
            return
        
        hotel_options = []
        for _, row in location_hotels.iterrows():
            stars = '⭐' * row['star_rating']
            hotel_options.append(f"{row['name']} - {row['type']} {stars} (⭐{row['rating']}) - LKR {row['price_per_night']}/night")
        
        hotel_idx = self.get_user_choice("Select Hotel:", hotel_options)
        hotel_info = location_hotels.iloc[hotel_idx]
        
        # Get reservation details
        print(f"\nBooking for: {hotel_info['name']}")
        check_in_date = self.get_date_input("Check-in Date")
        check_out_date = self.get_date_input("Check-out Date (must be after check-in)")
        
        room_types = ["Standard", "Deluxe", "Suite", "Family"]
        room_type_idx = self.get_user_choice("Room Type:", room_types)
        room_type = room_types[room_type_idx]
        
        number_of_rooms = self.get_number_input("Number of Rooms", 1, 10, 1)
        special_requests = input("Special Requests (optional): ").strip()
        
        # Calculate cost and confirm
        try:
            check_in = datetime.strptime(check_in_date, "%Y-%m-%d")
            check_out = datetime.strptime(check_out_date, "%Y-%m-%d")
            
            if check_out <= check_in:
                print("❌ Check-out date must be after check-in date")
                return
            
            nights = (check_out - check_in).days
            total_cost = hotel_info['price_per_night'] * nights * number_of_rooms
            
            print(f"\n📋 Reservation Summary")
            print("-" * 30)
            print(f"Hotel: {hotel_info['name']}")
            print(f"Location: {selected_location}")
            print(f"Check-in: {check_in_date}")
            print(f"Check-out: {check_out_date}")
            print(f"Nights: {nights}")
            print(f"Guests: {people} people")
            print(f"Rooms: {number_of_rooms} × {room_type}")
            print(f"Total Cost: LKR {total_cost:,}")
            
            if self.confirm_booking():
                reservation_data = {
                    'type': 'Hotel',
                    'name': name,
                    'email': email.lower(),
                    'phone': phone,
                    'people': people,
                    'hotel': hotel_info['name'],
                    'location': selected_location,
                    'check_in': check_in_date,
                    'check_out': check_out_date,
                    'nights': nights,
                    'room_type': room_type,
                    'rooms': number_of_rooms,
                    'requests': special_requests,
                    'total_cost': total_cost
                }
                
                result = self.reservation_manager.make_reservation(reservation_data)
                
                if result['success']:
                    print(f"\n✅ Hotel reservation confirmed! Your booking ID is: {result['id']}")
                    print(f"📧 You can find your booking later using email: {email.lower()}")
                else:
                    print(f"❌ Error making reservation: {result.get('error', 'Unknown error')}")
        
        except ValueError:
            print("❌ Invalid date format")
    
    def make_attraction_reservation(self, name, email, phone, people):
        """Make attraction reservation"""
        print("\n🎯 Attraction Booking")
        print("-" * 40)
        
        # Select location and attraction
        location_idx = self.get_user_choice("Select Location:", DataGenerator.LOCATIONS)
        selected_location = DataGenerator.LOCATIONS[location_idx]
        
        location_attractions = self.data['attractions'][self.data['attractions']['location'] == selected_location]
        
        if len(location_attractions) == 0:
            print("❌ No attractions found in this location")
            return
        
        attraction_options = []
        for _, row in location_attractions.iterrows():
            fee_text = "Free" if row['entry_fee'] == 0 else f"LKR {row['entry_fee']}"
            attraction_options.append(f"{row['name']} - {row['category']} (⭐{row['rating']}) - {fee_text}")
        
        attr_idx = self.get_user_choice("Select Attraction:", attraction_options)
        attraction_info = location_attractions.iloc[attr_idx]
        
        # Get reservation details
        print(f"\nBooking for: {attraction_info['name']}")
        visit_date = self.get_date_input("Visit Date")
        
        time_options = ["9:00 AM", "11:00 AM", "1:00 PM", "3:00 PM", "5:00 PM"]
        time_idx = self.get_user_choice("Preferred Time:", time_options)
        visit_time = time_options[time_idx]
        
        special_requests = input("Special Requests (optional): ").strip()
        
        # Calculate cost and confirm
        total_cost = attraction_info['entry_fee'] * people
        
        print(f"\n📋 Booking Summary")
        print("-" * 30)
        print(f"Attraction: {attraction_info['name']}")
        print(f"Location: {selected_location}")
        print(f"Visit Date: {visit_date}")
        print(f"Visit Time: {visit_time}")
        print(f"Party Size: {people} people")
        cost_text = "Free Entry!" if total_cost == 0 else f"LKR {total_cost:,}"
        print(f"Total Cost: {cost_text}")
        
        if self.confirm_booking():
            reservation_data = {
                'type': 'Attraction',
                'name': name,
                'email': email.lower(),
                'phone': phone,
                'people': people,
                'attraction': attraction_info['name'],
                'location': selected_location,
                'date': visit_date,
                'time': visit_time,
                'requests': special_requests,
                'total_cost': total_cost
            }
            
            result = self.reservation_manager.make_reservation(reservation_data)
            
            if result['success']:
                print(f"\n✅ Attraction booking confirmed! Your booking ID is: {result['id']}")
                print(f"📧 You can find your booking later using email: {email.lower()}")
            else:
                print(f"❌ Error making reservation: {result.get('error', 'Unknown error')}")
    
    def show_bookings(self):
        """Show user bookings"""
        self.display_header("MY BOOKINGS")
        
        customer_email = input("Enter your email address: ").strip()
        
        if not customer_email:
            print("❌ Email address is required")
            self.pause()
            return
        
        reservations = self.reservation_manager.get_reservations_by_email(customer_email)
        
        if reservations:
            print(f"\n✅ Found {len(reservations)} booking(s)")
            print("=" * 80)
            
            for i, reservation in enumerate(reservations, 1):
                entity_name = reservation.get('restaurant') or reservation.get('hotel') or reservation.get('attraction')
                print(f"\n{i}. {entity_name} - Booking ID: {reservation['id']}")
                print(f"   Type: {reservation['type']}")
                print(f"   Location: {reservation['location']}")
                print(f"   Status: {reservation['status']}")
                
                if reservation['type'] == 'Hotel':
                    print(f"   Check-in: {reservation['check_in']}")
                    print(f"   Check-out: {reservation['check_out']}")
                else:
                    print(f"   Date: {reservation['date']}")
                
                print(f"   People: {reservation['people']}")
                
                if 'total_cost' in reservation:
                    try:
                        cost = int(reservation['total_cost'])
                        print(f"   Cost: LKR {cost:,}")
                    except (ValueError, TypeError):
                        print(f"   Cost: {reservation['total_cost']}")
                elif 'estimated_cost' in reservation:
                    try:
                        cost = int(reservation['estimated_cost'])
                        print(f"   Estimated Cost: LKR {cost:,}")
                    except (ValueError, TypeError):
                        print(f"   Estimated Cost: {reservation['estimated_cost']}")
                
                if reservation.get('requests'):
                    print(f"   Special Requests: {reservation['requests']}")
                
                # Cancel option
                if reservation['status'] == 'Confirmed':
                    cancel = input(f"   Cancel this booking? (y/N): ").strip().lower()
                    if cancel in ['y', 'yes']:
                        result = self.reservation_manager.cancel_reservation(reservation['id'])
                        if result['success']:
                            print("   ✅ Booking cancelled successfully!")
                        else:
                            print(f"   ❌ Error cancelling booking: {result.get('error', 'Unknown error')}")
                
                print("-" * 80)
        else:
            print("ℹ️ No bookings found for this email address.")
        
        self.pause()
    
    def budget_planner(self):
        """Budget planning functionality"""
        self.display_header("TRIP BUDGET PLANNER")
        
        print("Plan your trip budget and get cost estimates!")
        
        # Get trip details
        location_idx = self.get_user_choice("Destination:", DataGenerator.LOCATIONS)
        trip_location = DataGenerator.LOCATIONS[location_idx]
        
        num_days = self.get_number_input("Number of Days", 1, 14, 3)
        num_people = self.get_number_input("Number of People", 1, 10, 2)
        meals_per_day = self.get_number_input("Meals per Day", 1, 5, 3)
        num_attractions = self.get_number_input("Attractions to Visit", 1, 20, 5)
        hotel_nights = self.get_number_input("Hotel Nights", 0, 14, max(0, num_days-1))
        
        # Calculate costs
        loc_rest = self.data['restaurants'][self.data['restaurants']['location'] == trip_location]
        loc_hotels = self.data['hotels'][self.data['hotels']['location'] == trip_location]
        loc_attr = self.data['attractions'][self.data['attractions']['location'] == trip_location]
        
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
            selected_attractions = loc_attr.nsmallest(min(num_attractions, len(loc_attr)), 'entry_fee')
            attraction_cost = selected_attractions['entry_fee'].sum() * num_people
        
        total_cost = food_cost + accommodation_cost + attraction_cost
        
        # Display results
        print(f"\n💵 Budget Breakdown for {trip_location}")
        print("=" * 60)
        print(f"🍽️ Food:           LKR {food_cost:,.0f}")
        print(f"🏨 Accommodation:  LKR {accommodation_cost:,.0f}")
        print(f"🎯 Attractions:    LKR {attraction_cost:,.0f}")
        print("-" * 60)
        print(f"💰 TOTAL:          LKR {total_cost:,.0f}")
        print(f"💰 Per Person:     LKR {total_cost/num_people:,.0f}")
        
        # Budget analysis
        per_person_total = total_cost / num_people
        print(f"\n💡 Budget Analysis")
        print("-" * 30)
        
        if per_person_total < 20000:
            print("✅ Budget-friendly trip! Great for backpackers and budget travelers.")
        elif per_person_total < 50000:
            print("✅ Moderate budget. Good balance of comfort and affordability.")
        else:
            print("✅ Premium trip. Luxury accommodations and fine dining expected.")
        
        # Money-saving tips
        print(f"\n💸 Money-Saving Tips for {trip_location}")
        print("-" * 50)
        
        if len(loc_rest) > 0:
            budget_rest = loc_rest.nsmallest(3, 'avg_cost_per_person')
            print("Budget Restaurants:")
            for _, row in budget_rest.iterrows():
                print(f"• {row['name']}: LKR {row['avg_cost_per_person']}/person")
        
        if len(loc_hotels) > 0:
            budget_hotels = loc_hotels.nsmallest(3, 'price_per_night')
            print("\nBudget Hotels:")
            for _, row in budget_hotels.iterrows():
                print(f"• {row['name']}: LKR {row['price_per_night']}/night")
        
        if len(loc_attr) > 0:
            free_attractions = loc_attr[loc_attr['entry_fee'] == 0]
            if len(free_attractions) > 0:
                print("\n🆓 Free Attractions:")
                for _, row in free_attractions.iterrows():
                    print(f"• {row['name']} - {row['category']} (⭐{row['rating']})")
        
        self.pause()
    
    def show_analytics(self):
        """Show analytics and statistics"""
        self.display_header("TOURISM ANALYTICS")
        
        # Calculate overview metrics
        avg_rest_rating = self.data['restaurants']['rating'].mean()
        avg_hotel_rating = self.data['hotels']['rating'].mean()
        avg_attr_rating = self.data['attractions']['rating'].mean()
        avg_hotel_price = self.data['hotels']['price_per_night'].mean()
        
        print("📈 Overview Metrics")
        print("=" * 50)
        print(f"Average Restaurant Rating: ⭐ {avg_rest_rating:.2f}")
        print(f"Average Hotel Rating:      ⭐ {avg_hotel_rating:.2f}")
        print(f"Average Attraction Rating: ⭐ {avg_attr_rating:.2f}")
        print(f"Average Hotel Price:       LKR {avg_hotel_price:,.0f}")
        
        # Location analysis
        print(f"\n📊 Location Analysis")
        print("=" * 60)
        
        for location in DataGenerator.LOCATIONS:
            loc_rest = self.data['restaurants'][self.data['restaurants']['location'] == location]
            loc_hotels = self.data['hotels'][self.data['hotels']['location'] == location]
            loc_attr = self.data['attractions'][self.data['attractions']['location'] == location]
            
            print(f"\n📍 {location}:")
            print(f"   Restaurants: {len(loc_rest)} (Avg Rating: {loc_rest['rating'].mean():.2f})" if len(loc_rest) > 0 else "   Restaurants: 0")
            print(f"   Hotels: {len(loc_hotels)} (Avg Rating: {loc_hotels['rating'].mean():.2f})" if len(loc_hotels) > 0 else "   Hotels: 0")
            print(f"   Attractions: {len(loc_attr)} (Avg Rating: {loc_attr['rating'].mean():.2f})" if len(loc_attr) > 0 else "   Attractions: 0")
        
        # Price analysis
        print(f"\n💰 Price Analysis")
        print("=" * 40)
        
        rest_prices = self.data['restaurants']['avg_cost_per_person']
        hotel_prices = self.data['hotels']['price_per_night']
        
        print(f"Restaurant Prices (per person):")
        print(f"   Mean: LKR {rest_prices.mean():.0f}")
        print(f"   Median: LKR {rest_prices.median():.0f}")
        print(f"   Min: LKR {rest_prices.min():.0f}")
        print(f"   Max: LKR {rest_prices.max():.0f}")
        
        print(f"\nHotel Prices (per night):")
        print(f"   Mean: LKR {hotel_prices.mean():.0f}")
        print(f"   Median: LKR {hotel_prices.median():.0f}")
        print(f"   Min: LKR {hotel_prices.min():.0f}")
        print(f"   Max: LKR {hotel_prices.max():.0f}")
        
        # Booking statistics
        print(f"\n🎫 Booking Statistics")
        print("=" * 40)
        
        try:
            with open("reservations.json", 'r') as f:
                all_reservations = json.load(f)
            
            if all_reservations:
                total_bookings = len(all_reservations)
                confirmed_bookings = len([r for r in all_reservations if r.get('status') == 'Confirmed'])
                cancelled_bookings = len([r for r in all_reservations if r.get('status') == 'Cancelled'])
                
                print(f"Total Bookings: {total_bookings}")
                print(f"Confirmed: {confirmed_bookings}")
                print(f"Cancelled: {cancelled_bookings}")
                
                # Recent bookings
                print(f"\nRecent Bookings:")
                recent = all_reservations[-5:] if len(all_reservations) > 5 else all_reservations
                for booking in reversed(recent):
                    entity_name = booking.get('restaurant') or booking.get('hotel') or booking.get('attraction')
                    print(f"• {booking['type']} - {entity_name} ({booking['status']})")
            else:
                print("No bookings in the system yet.")
        
        except FileNotFoundError:
            print("No booking data available yet.")
        except Exception as e:
            print(f"Error loading statistics: {str(e)}")
        
        self.pause()
    
    def show_emergency_services(self):
        """Show emergency services"""
        self.display_header("EMERGENCY SERVICES")
        
        print("🚨 Emergency Services in Sri Lanka")
        print("=" * 60)
        
        # National emergency numbers
        print("National Emergency Numbers:")
        print("🚨 Police Emergency: 119")
        print("🚑 Ambulance: 110")
        print("🔥 Fire Department: 111")
        print("👮 Tourist Police: 1912")
        
        # Location-specific services
        print(f"\n📍 Location-Specific Emergency Services")
        print("=" * 60)
        
        for location in DataGenerator.LOCATIONS:
            loc_emergency = self.data['emergency'][self.data['emergency']['location'] == location]
            
            if len(loc_emergency) > 0:
                print(f"\n{location}:")
                for _, row in loc_emergency.iterrows():
                    print(f"   {row['service_type']}: {row['contact']}")
        
        self.pause()
    
    def show_about(self):
        """Show about information"""
        self.display_header("ABOUT")
        
        print("🇱🇰 Sri Lanka Tourism Assistant")
        print("=" * 50)
        print("A comprehensive tourism management system for Sri Lankan destinations")
        print()
        print("Features:")
        print("• Smart recommendations based on preferences and budget")
        print("• Advanced search and filtering capabilities")
        print("• Complete reservation management system")
        print("• Budget planning and cost estimation")
        print("• Statistical analysis and insights")
        print("• Emergency services information")
        print()
        print("Data Coverage:")
        print(f"• {len(self.data['restaurants'])} restaurants across {len(DataGenerator.LOCATIONS)} locations")
        print(f"• {len(self.data['hotels'])} hotels with various categories")
        print(f"• {len(self.data['attractions'])} tourist attractions")
        print(f"• Complete emergency services directory")
        print()
        print("Technical Features:")
        print("• Data validation using regex patterns")
        print("• File-based persistence with JSON format")
        print("• Statistical analysis using pandas and numpy")
        print("• Cross-platform compatibility")
        print()
        print("© 2025 Sri Lanka Tourism Assistant")
        print("Made with ❤️ for travelers")
        
        self.pause()
    
    def get_number_input(self, prompt, min_val, max_val, default):
        """Get validated number input"""
        while True:
            try:
                value = input(f"{prompt} [{min_val}-{max_val}] (default {default}): ").strip()
                if not value:
                    return default
                
                num = int(value)
                if min_val <= num <= max_val:
                    return num
                else:
                    print(f"❌ Please enter a number between {min_val} and {max_val}")
            except ValueError:
                print("❌ Please enter a valid number")
    
    def get_float_input(self, prompt, min_val, max_val, default):
        """Get validated float input"""
        while True:
            try:
                value = input(f"{prompt} [{min_val}-{max_val}] (default {default}): ").strip()
                if not value:
                    return default
                
                num = float(value)
                if min_val <= num <= max_val:
                    return num
                else:
                    print(f"❌ Please enter a number between {min_val} and {max_val}")
            except ValueError:
                print("❌ Please enter a valid number")
    
    def get_date_input(self, prompt):
        """Get validated date input"""
        while True:
            date_str = input(f"{prompt} (YYYY-MM-DD): ").strip()
            try:
                # Validate date format
                datetime.strptime(date_str, "%Y-%m-%d")
                
                # Check if date is not in the past
                input_date = datetime.strptime(date_str, "%Y-%m-%d").date()
                if input_date >= datetime.now().date():
                    return date_str
                else:
                    print("❌ Date cannot be in the past")
            except ValueError:
                print("❌ Please enter date in YYYY-MM-DD format")
    
    def get_validated_input(self, prompt, validator, error_msg):
        """Get validated input using a validator function"""
        while True:
            value = input(f"{prompt}: ").strip()
            if value and validator(value):
                return value
            else:
                print(f"❌ {error_msg}")
    
    def confirm_booking(self):
        """Confirm booking with user"""
        confirm = input("\n🎉 Confirm this booking? (y/N): ").strip().lower()
        return confirm in ['y', 'yes']
    
    # Validation functions
    def validate_email(self, email):
        """Validate email using regex pattern"""
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(email_pattern, email) is not None
    
    def validate_phone(self, phone):
        """Validate Sri Lankan phone numbers using regex"""
        phone_patterns = [
            r'^\+94-?[0-9]{2}-?[0-9]{7}$',
            r'^0[0-9]{2}-?[0-9]{7}$',
            r'^[0-9]{2}-?[0-9]{7}$',
            r'^\+94[0-9]{9}$',
            r'^0[0-9]{9}$'
        ]
        return any(re.match(pattern, phone.replace(' ', '')) for pattern in phone_patterns)
    
    def validate_name(self, name):
        """Validate name using regex"""
        name_pattern = r'^[a-zA-Z\s\.\'\-]{2,50}$'
        return re.match(name_pattern, name) is not None


class SimpleReservationManager:
    """
    Tourism Reservation Management System for Sri Lanka Tourism Assistant
    
    This class handles all reservation operations including booking creation,
    retrieval, and cancellation. It implements file-based persistence using
    JSON format for data storage, ensuring data integrity and accessibility.
    """
    
    def __init__(self, data_file="reservations.json"):
        self.reservations_file = data_file
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create reservations file if it doesn't exist"""
        if not os.path.exists(self.reservations_file):
            try:
                with open(self.reservations_file, 'w') as f:
                    json.dump([], f)
            except IOError as e:
                print(f"Error creating reservations file: {e}")
    
    def make_reservation(self, reservation_data):
        """Create a new reservation and save it to the data file"""
        try:
            with open(self.reservations_file, 'r') as f:
                reservations = json.load(f)
            
            reservation_data['id'] = str(uuid4())[:8].upper()
            reservation_data['timestamp'] = datetime.now().isoformat()
            reservation_data['status'] = 'Confirmed'
            
            reservations.append(reservation_data)
            
            with open(self.reservations_file, 'w') as f:
                json.dump(reservations, f, indent=2, default=str)
            
            return {'success': True, 'id': reservation_data['id']}
            
        except (IOError, json.JSONDecodeError) as e:
            return {'success': False, 'error': f"File operation failed: {str(e)}"}
        except Exception as e:
            return {'success': False, 'error': f"Unexpected error: {str(e)}"}
    
    def get_reservations_by_email(self, email):
        """Retrieve all reservations for a specific customer email"""
        try:
            with open(self.reservations_file, 'r') as f:
                reservations = json.load(f)
            return [r for r in reservations if r.get('email', '').lower() == email.lower()]
        except (IOError, json.JSONDecodeError):
            return []
        except Exception:
            return []
    
    def cancel_reservation(self, reservation_id):
        """Cancel an existing reservation by updating its status"""
        try:
            with open(self.reservations_file, 'r') as f:
                reservations = json.load(f)
            
            reservation_found = False
            for r in reservations:
                if r.get('id') == reservation_id:
                    r['status'] = 'Cancelled'
                    r['cancelled_at'] = datetime.now().isoformat()
                    reservation_found = True
                    break
            
            if not reservation_found:
                return {'success': False, 'error': 'Reservation not found'}
            
            with open(self.reservations_file, 'w') as f:
                json.dump(reservations, f, indent=2, default=str)
            
            return {'success': True}
            
        except (IOError, json.JSONDecodeError) as e:
            return {'success': False, 'error': f'File operation failed: {str(e)}'}
        except Exception as e:
            return {'success': False, 'error': f'Unexpected error: {str(e)}'}


class DataGenerator:
    """
    Synthetic Tourism Data Generator for Sri Lankan Destinations
    
    This class generates comprehensive tourism data for major Sri Lankan destinations,
    creating realistic datasets for restaurants, hotels, attractions, and emergency services.
    """
    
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
        """Generate restaurant data"""
        import random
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
        """Generate hotel data"""
        import random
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
        """Generate attraction data"""
        import random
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
        """Generate emergency services data"""
        import random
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


def main():
    """Main function to run the application"""
    try:
        print("Starting Sri Lanka Tourism Assistant...")
        app = TerminalUI()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Thank you for using Sri Lanka Tourism Assistant!")
        print("Have a wonderful trip! 🇱🇰")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("Please restart the application.")


if __name__ == "__main__":
    main()