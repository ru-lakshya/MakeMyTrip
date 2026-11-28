from datetime import date, timedelta
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as django_login, logout as django_logout
from django.contrib.auth.models import User
from .models import Booking


# ---------- helper functions ----------

def get_today_and_tomorrow():
    # today and tomorrow as YYYY-MM-DD strings (used for date inputs)
    today = date.today()
    tomorrow = today + timedelta(days=1)
    return today.isoformat(), tomorrow.isoformat()


def get_trending_destinations():
    # trending destinations for the hotels page
    return [
        {
            'name': 'Goa',
            'tag': 'Beach & Parties',
            'properties': '4,500+ Properties',
            'image': 'travel/images/goa.jpg',
            'avg_price': '₹2,499',
        },
        {
            'name': 'Manali',
            'tag': 'Mountains & Snow',
            'properties': '2,800+ Properties',
            'image': 'travel/images/manali.jpg',
            'avg_price': '₹1,999',
        },
        {
            'name': 'Kashmir',
            'tag': 'Paradise & Valleys',
            'properties': '1,900+ Properties',
            'image': 'travel/images/kashmir.jpg',
            'avg_price': '₹3,200',
        },
        {
            'name': 'Kerala',
            'tag': 'Backwaters & Nature',
            'properties': '3,100+ Properties',
            'image': 'travel/images/kerala.jpg',
            'avg_price': '₹2,799',
        },
    ]


def get_popular_flight_routes():
    # popular flight routes for the flights page
    return [
        {
            'from_city': 'New Delhi',
            'to_city': 'Mumbai',
            'tag': 'Business & Capital',
            'duration': '2h 15m · Non-stop',
            'price': '₹4,500',
            'image': 'travel/images/goa.jpg',
        },
        {
            'from_city': 'Mumbai',
            'to_city': 'Goa',
            'tag': 'Beach & Weekend',
            'duration': '1h 20m · Non-stop',
            'price': '₹3,200',
            'image': 'travel/images/goa.jpg',
        },
        {
            'from_city': 'New Delhi',
            'to_city': 'Srinagar',
            'tag': 'Himalayan Escape',
            'duration': '1h 35m · Non-stop',
            'price': '₹4,850',
            'image': 'travel/images/kashmir.jpg',
        },
        {
            'from_city': 'Bengaluru',
            'to_city': 'Kochi',
            'tag': 'Coast & Backwaters',
            'duration': '1h 10m · Non-stop',
            'price': '₹2,990',
            'image': 'travel/images/kerala.jpg',
        },
    ]


def get_sample_hotels(city):
    # sample hotel data for a city
    return [
        {
            'id': 1,
            'name': f'The Grand {city} Resort & Luxury Spa',
            'stars': 5,
            'star_label': '5 Star Luxury',
            'location': f'Prime Beachfront Area, {city}',
            'distance': '350m from center',
            'rating': 4.8,
            'rating_label': 'Excellent',
            'reviews_count': '2,840',
            'price': 11500,
            'original_price': 15000,
            'taxes': 1380,
            'image': 'https://images.unsplash.com/photo-1566073771259-6a8506099945?w=600&auto=format&fit=crop&q=80',
            'amenities': ['Free Breakfast', 'Swimming Pool', 'Spa & Wellness', 'Free WiFi', 'Couple Friendly'],
            'free_cancellation': True,
            'room_type': 'Deluxe Ocean View King Suite',
        },
        {
            'id': 2,
            'name': f'Royal Heritage Palace & Suites {city}',
            'stars': 4,
            'star_label': '4 Star Premium',
            'location': f'Heritage Boulevard, {city}',
            'distance': '1.2 km from main market',
            'rating': 4.5,
            'rating_label': 'Very Good',
            'reviews_count': '1,620',
            'price': 5400,
            'original_price': 7200,
            'taxes': 650,
            'image': 'https://images.unsplash.com/photo-1582719508461-905c673771fd?w=600&auto=format&fit=crop&q=80',
            'amenities': ['Free Breakfast', 'Free WiFi', 'Swimming Pool', 'Multi-Cuisine Restaurant'],
            'free_cancellation': True,
            'room_type': 'Executive Garden View Room',
        },
        {
            'id': 3,
            'name': f'Silver Palm Waterfront Boutique Hotel',
            'stars': 4,
            'star_label': '4 Star Boutique',
            'location': f'Scenic Coastal Road, {city}',
            'distance': '600m from promenade',
            'rating': 4.6,
            'rating_label': 'Excellent',
            'reviews_count': '980',
            'price': 7800,
            'original_price': 9900,
            'taxes': 940,
            'image': 'https://images.unsplash.com/photo-1542314831-068cd1dbfeeb?w=600&auto=format&fit=crop&q=80',
            'amenities': ['Free Breakfast', 'Free Cancellation', 'Swimming Pool', 'Couple Friendly', 'Bar & Lounge'],
            'free_cancellation': True,
            'room_type': 'Premium Poolside Suite',
        },
        {
            'id': 4,
            'name': f'Cozy Nest Boutique Suites',
            'stars': 3,
            'star_label': '3 Star Comfort',
            'location': f'Central Tourist Hub, {city}',
            'distance': '450m from shopping district',
            'rating': 4.2,
            'rating_label': 'Very Good',
            'reviews_count': '750',
            'price': 3200,
            'original_price': 4500,
            'taxes': 380,
            'image': 'https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?w=600&auto=format&fit=crop&q=80',
            'amenities': ['Free WiFi', 'Air Conditioning', 'Free Cancellation', 'Couple Friendly'],
            'free_cancellation': True,
            'room_type': 'Standard Deluxe Double',
        },
        {
            'id': 5,
            'name': f'Urban Stay Comfort Inn & Suites',
            'stars': 3,
            'star_label': '3 Star Business',
            'location': f'Commercial Junction, {city}',
            'distance': '2.5 km from transit station',
            'rating': 4.0,
            'rating_label': 'Good',
            'reviews_count': '1,120',
            'price': 2400,
            'original_price': 3400,
            'taxes': 290,
            'image': 'https://images.unsplash.com/photo-1590490360182-c33d57733427?w=600&auto=format&fit=crop&q=80',
            'amenities': ['Free WiFi', 'Free Breakfast', '24h Room Service', 'Air Conditioning'],
            'free_cancellation': False,
            'room_type': 'Classic Business Twin Room',
        },
        {
            'id': 6,
            'name': f'Backpackers Haven & Social Hostel',
            'stars': 2,
            'star_label': 'Budget Friendly',
            'location': f'Old Town Lane, {city}',
            'distance': '800m from historic center',
            'rating': 3.9,
            'rating_label': 'Good',
            'reviews_count': '510',
            'price': 1350,
            'original_price': 1900,
            'taxes': 160,
            'image': 'https://images.unsplash.com/photo-1555854877-bab0e564b8d5?w=600&auto=format&fit=crop&q=80',
            'amenities': ['Free WiFi', 'Air Conditioning', 'Cafe & Lounge'],
            'free_cancellation': True,
            'room_type': 'Private Bunk / Solo Pod',
        },
    ]


def check_hotel_price_match(price, selected_ranges):
    # check if price is inside one of the selected ranges
    if not selected_ranges:
        return True
    for r in selected_ranges:
        if r == 'budget' and price < 2500:
            return True
        if r == 'mid' and 2500 <= price <= 6000:
            return True
        if r == 'premium' and 6000 < price <= 10000:
            return True
        if r == 'luxury' and price > 10000:
            return True
    return False


def filter_and_sort_hotels(hotels, selected_prices=None, selected_stars=None,
                           selected_ratings=None, selected_amenities=None,
                           sort_by='recommended'):
    # apply filters and sorting to the hotel list
    filtered = []
    for h in hotels:
        # 1. Price range filter
        if selected_prices and not check_hotel_price_match(h['price'], selected_prices):
            continue

        # 2. Star rating filter
        if selected_stars and str(h['stars']) not in selected_stars:
            continue

        # 3. User review score filter
        if selected_ratings:
            match_rating = False
            for min_r in selected_ratings:
                try:
                    if h['rating'] >= float(min_r):
                        match_rating = True
                        break
                except ValueError:
                    pass
            if not match_rating:
                continue

        # 4. Amenities filter
        if selected_amenities:
            hotel_amenities_lower = [a.lower() for a in h.get('amenities', [])]
            match_all_amenities = True
            for a in selected_amenities:
                if a == 'cancellation':
                    if not h.get('free_cancellation', False):
                        match_all_amenities = False
                        break
                else:
                    if not any(a.lower() in item for item in hotel_amenities_lower):
                        match_all_amenities = False
                        break
            if not match_all_amenities:
                continue

        filtered.append(h)

    # Sorting
    if sort_by == 'price_low':
        filtered.sort(key=lambda x: x['price'])
    elif sort_by == 'price_high':
        filtered.sort(key=lambda x: x['price'], reverse=True)
    elif sort_by == 'rating_high':
        filtered.sort(key=lambda x: x['rating'], reverse=True)
    else:
        filtered.sort(key=lambda x: x['id'])

    return filtered


def get_sample_flights(from_city=None, to_city=None):
    # sample flight data between two cities
    origin = from_city or 'New Delhi'
    destination = to_city or 'Mumbai'
    return [
        {
            'id': 1,
            'airline': 'IndiGo',
            'airline_slug': 'indigo',
            'flight_code': '6E - Sample Flight',
            'from_city': origin,
            'to_city': destination,
            'departure_time': '06:00',
            'arrival_time': '08:15',
            'duration': '2h 15m',
            'duration_minutes': 135,
            'stops': 0,
            'stops_label': 'Non Stop',
            'price': 4500,
            'price_formatted': '4,500',
            'recommended_rank': 1,
        },
        {
            'id': 2,
            'airline': 'Air India',
            'airline_slug': 'air-india',
            'flight_code': 'AI - Sample Flight',
            'from_city': origin,
            'to_city': destination,
            'departure_time': '09:30',
            'arrival_time': '12:00',
            'duration': '2h 30m',
            'duration_minutes': 150,
            'stops': 0,
            'stops_label': 'Non Stop',
            'price': 5200,
            'price_formatted': '5,200',
            'recommended_rank': 2,
        },
        {
            'id': 3,
            'airline': 'Akasa Air',
            'airline_slug': 'akasa-air',
            'flight_code': 'QP - Sample Flight',
            'from_city': origin,
            'to_city': destination,
            'departure_time': '14:00',
            'arrival_time': '16:20',
            'duration': '2h 20m',
            'duration_minutes': 140,
            'stops': 0,
            'stops_label': 'Non Stop',
            'price': 4850,
            'price_formatted': '4,850',
            'recommended_rank': 3,
        },
        {
            'id': 4,
            'airline': 'SpiceJet',
            'airline_slug': 'spicejet',
            'flight_code': 'SG - Sample Flight',
            'from_city': origin,
            'to_city': destination,
            'departure_time': '18:45',
            'arrival_time': '22:15',
            'duration': '3h 30m',
            'duration_minutes': 210,
            'stops': 1,
            'stops_label': '1 Stop',
            'price': 3999,
            'price_formatted': '3,999',
            'recommended_rank': 4,
        },
    ]


def get_flight_time_category(time_string):
    # convert departure time like '06:00' to early/morning/afternoon/evening
    try:
        hour = int(time_string.split(':')[0])
    except (ValueError, IndexError):
        hour = 0
    if hour < 6:
        return 'early'
    elif hour < 12:
        return 'morning'
    elif hour < 18:
        return 'afternoon'
    else:
        return 'evening'


def filter_and_sort_flights(flights, stops=None, times=None, airlines=None, sort_by='recommended'):
    # apply filters and sorting to the flight list
    filtered = []
    for fl in flights:
        # 1. Stops filter
        if stops:
            match_stop = False
            for s in stops:
                if s == '2' and fl['stops'] >= 2:
                    match_stop = True
                    break
                elif str(fl['stops']) == s:
                    match_stop = True
                    break
            if not match_stop:
                continue

        # 2. Time category filter
        if times:
            cat = get_flight_time_category(fl['departure_time'])
            if cat not in times:
                continue

        # 3. Airline filter
        if airlines:
            if fl['airline_slug'] not in airlines:
                continue

        filtered.append(fl)

    # Sorting
    if sort_by == 'cheapest':
        filtered.sort(key=lambda x: x['price'])
    elif sort_by == 'fastest':
        filtered.sort(key=lambda x: x['duration_minutes'])
    else:
        filtered.sort(key=lambda x: x['recommended_rank'])

    return filtered


def get_sample_holiday_packages(destination_filter=None, theme_filter=None):
    # sample holiday packages, can filter by destination and theme
    packages = [
        {
            'id': 1,
            'title': 'Magical Kashmir Valley with Luxury Houseboat Stay',
            'destination': 'Kashmir',
            'duration': '5 Days / 4 Nights',
            'price': '18,499',
            'original_price': '24,000',
            'rating': 4.9,
            'reviews_count': '1,240',
            'theme': 'Honeymoon',
            'inclusions': ['Flights Included', '4-Star Hotels', 'Daily Breakfast & Dinner', 'Dal Lake Shikara', 'Private Cab'],
            'image': 'travel/images/kashmir.jpg',
            'is_static_image': True,
        },
        {
            'id': 2,
            'title': 'Goa Beachfront Escape with Sunset Island Cruise',
            'destination': 'Goa',
            'duration': '4 Days / 3 Nights',
            'price': '12,999',
            'original_price': '17,500',
            'rating': 4.8,
            'reviews_count': '2,150',
            'theme': 'Beach',
            'inclusions': ['Beachfront Resort', 'Airport Transfers', 'North & South Goa Tours', 'Water Sports Pass', 'Breakfast'],
            'image': 'travel/images/goa.jpg',
            'is_static_image': True,
        },
        {
            'id': 3,
            'title': 'Scenic Kerala Backwaters & Munnar Tea Plantation',
            'destination': 'Kerala',
            'duration': '6 Days / 5 Nights',
            'price': '21,500',
            'original_price': '28,000',
            'rating': 4.9,
            'reviews_count': '980',
            'theme': 'Family',
            'inclusions': ['Deluxe Houseboat Stay', 'Munnar Hill Resort', 'Spice Plantation Tour', 'Private AC Cab', 'All Meals'],
            'image': 'travel/images/kerala.jpg',
            'is_static_image': True,
        },
        {
            'id': 4,
            'title': 'Himachal Snow Adventure & Rohtang Pass Excursion',
            'destination': 'Manali',
            'duration': '5 Days / 4 Nights',
            'price': '15,800',
            'original_price': '21,000',
            'rating': 4.7,
            'reviews_count': '1,410',
            'theme': 'Mountains',
            'inclusions': ['Mountain View Resort', 'Solang Valley Tour', 'Rohtang Pass Permit', 'Bonfire Night', 'Daily Meals'],
            'image': 'travel/images/manali.jpg',
            'is_static_image': True,
        },
        {
            'id': 5,
            'title': 'Royal Rajasthan Heritage, Forts & Desert Safari',
            'destination': 'Rajasthan',
            'duration': '6 Days / 5 Nights',
            'price': '24,999',
            'original_price': '32,000',
            'rating': 4.8,
            'reviews_count': '870',
            'theme': 'Heritage',
            'inclusions': ['Heritage Haveli Stays', 'Sam Sand Dunes Camp', 'Camel Safari & Folk Dance', 'Fort Entry Passes'],
            'image': 'https://images.unsplash.com/photo-1599661046289-e31897846e41?w=600&auto=format&fit=crop&q=80',
            'is_static_image': False,
        },
        {
            'id': 6,
            'title': 'Andaman Island Paradise with Coral Reef Scuba Diving',
            'destination': 'Andaman',
            'duration': '6 Days / 5 Nights',
            'price': '28,999',
            'original_price': '36,500',
            'rating': 4.9,
            'reviews_count': '1,110',
            'theme': 'Adventure',
            'inclusions': ['Radhanagar Beach Resort', 'Havelock Island Cruise Ferry', 'Intro Scuba Session', 'Cellular Jail Light & Sound'],
            'image': 'https://images.unsplash.com/photo-1589182373726-e4f658ab50f0?w=600&auto=format&fit=crop&q=80',
            'is_static_image': False,
        },
    ]

    # Filter by destination keyword if provided
    if destination_filter and destination_filter.strip():
        search_query = destination_filter.strip().lower()
        packages = [
            pkg for pkg in packages
            if search_query in pkg['destination'].lower() or search_query in pkg['title'].lower()
        ]

    # Filter by theme category if provided
    if theme_filter and theme_filter.strip() and theme_filter.strip().lower() != 'all':
        theme_query = theme_filter.strip().lower()
        packages = [
            pkg for pkg in packages
            if theme_query == pkg['theme'].lower()
        ]

    return packages


def get_sample_trains(from_station=None, to_station=None):
    # sample train data
    origin = from_station or 'New Delhi (NDLS)'
    destination = to_station or 'Varanasi Jn (BSB)'

    trains = [
        {
            'number': '22436',
            'name': 'Vande Bharat Express',
            'from_station': origin,
            'to_station': destination,
            'departure_time': '06:00',
            'arrival_time': '14:00',
            'duration': '08h 00m',
            'running_days': [
                {'code': 'M', 'name': 'Mon', 'active': True},
                {'code': 'T', 'name': 'Tue', 'active': True},
                {'code': 'W', 'name': 'Wed', 'active': True},
                {'code': 'T', 'name': 'Thu', 'active': False},
                {'code': 'F', 'name': 'Fri', 'active': True},
                {'code': 'S', 'name': 'Sat', 'active': True},
                {'code': 'S', 'name': 'Sun', 'active': True},
            ],
            'classes': [
                {'code': 'CC', 'name': 'AC Chair Car', 'price': '₹1,750', 'status': 'AVAILABLE 42', 'status_type': 'available'},
                {'code': 'EC', 'name': 'Exec Chair Car', 'price': '₹3,300', 'status': 'AVAILABLE 12', 'status_type': 'available'},
            ],
        },
        {
            'number': '12560',
            'name': 'Shiv Ganga Superfast Express',
            'from_station': origin,
            'to_station': destination,
            'departure_time': '20:05',
            'arrival_time': '06:10',
            'duration': '10h 05m',
            'running_days': [
                {'code': 'M', 'name': 'Mon', 'active': True},
                {'code': 'T', 'name': 'Tue', 'active': True},
                {'code': 'W', 'name': 'Wed', 'active': True},
                {'code': 'T', 'name': 'Thu', 'active': True},
                {'code': 'F', 'name': 'Fri', 'active': True},
                {'code': 'S', 'name': 'Sat', 'active': True},
                {'code': 'S', 'name': 'Sun', 'active': True},
            ],
            'classes': [
                {'code': 'SL', 'name': 'Sleeper', 'price': '₹445', 'status': 'RAC 18', 'status_type': 'rac'},
                {'code': '3A', 'name': 'AC 3 Tier', 'price': '₹1,180', 'status': 'AVAILABLE 28', 'status_type': 'available'},
                {'code': '2A', 'name': 'AC 2 Tier', 'price': '₹1,690', 'status': 'AVAILABLE 14', 'status_type': 'available'},
                {'code': '1A', 'name': 'AC 1st Class', 'price': '₹2,850', 'status': 'AVAILABLE 04', 'status_type': 'available'},
            ],
        },
        {
            'number': '15128',
            'name': 'Kashi Vishwanath Express',
            'from_station': origin,
            'to_station': destination,
            'departure_time': '11:35',
            'arrival_time': '04:40',
            'duration': '17h 05m',
            'running_days': [
                {'code': 'M', 'name': 'Mon', 'active': True},
                {'code': 'T', 'name': 'Tue', 'active': True},
                {'code': 'W', 'name': 'Wed', 'active': True},
                {'code': 'T', 'name': 'Thu', 'active': True},
                {'code': 'F', 'name': 'Fri', 'active': True},
                {'code': 'S', 'name': 'Sat', 'active': True},
                {'code': 'S', 'name': 'Sun', 'active': True},
            ],
            'classes': [
                {'code': 'SL', 'name': 'Sleeper', 'price': '₹420', 'status': 'WL 12', 'status_type': 'wl'},
                {'code': '3A', 'name': 'AC 3 Tier', 'price': '₹1,140', 'status': 'AVAILABLE 08', 'status_type': 'available'},
                {'code': '2A', 'name': 'AC 2 Tier', 'price': '₹1,630', 'status': 'AVAILABLE 06', 'status_type': 'available'},
            ],
        },
        {
            'number': '12952',
            'name': 'Mumbai Tejas Rajdhani Express',
            'from_station': origin,
            'to_station': destination,
            'departure_time': '16:55',
            'arrival_time': '08:35',
            'duration': '15h 40m',
            'running_days': [
                {'code': 'M', 'name': 'Mon', 'active': True},
                {'code': 'T', 'name': 'Tue', 'active': True},
                {'code': 'W', 'name': 'Wed', 'active': True},
                {'code': 'T', 'name': 'Thu', 'active': True},
                {'code': 'F', 'name': 'Fri', 'active': True},
                {'code': 'S', 'name': 'Sat', 'active': True},
                {'code': 'S', 'name': 'Sun', 'active': True},
            ],
            'classes': [
                {'code': '3A', 'name': 'AC 3 Tier', 'price': '₹2,420', 'status': 'AVAILABLE 64', 'status_type': 'available'},
                {'code': '2A', 'name': 'AC 2 Tier', 'price': '₹3,410', 'status': 'AVAILABLE 22', 'status_type': 'available'},
                {'code': '1A', 'name': 'AC 1st Class', 'price': '₹5,120', 'status': 'AVAILABLE 08', 'status_type': 'available'},
            ],
        },
    ]
    return trains


def get_coming_soon_details(service_key, default_title='Service'):
    # details for the coming soon page of each service
    services_data = {
        'buses': {
            'title': 'Buses',
            'tagline': 'Intercity & Sleeper Bus Bookings',
            'description': 'We are partnering with state RTCs and top private bus operators across India to bring you reliable, comfortable, and affordable bus journeys.',
            'icon': 'travel/images/icon_buses.svg',
            'features': [
                'Live GPS bus tracking and status updates',
                'Comfortable Sleeper, AC, and Luxury Volvo buses',
                'Zero convenience fee launch discounts',
                'Instant ticket confirmation delivered on WhatsApp',
            ],
        },
        'tours': {
            'title': 'Tours & Attractions',
            'tagline': 'Curated Sightseeing, Activities & Day Trips',
            'description': 'Discover top-rated city tours, skip-the-line museum tickets, adventure sports, and scenic excursions with certified local guides.',
            'icon': 'travel/images/icon_tours.svg',
            'features': [
                'Guaranteed entry and skip-the-line passes',
                'Verified local tour operators and English-speaking guides',
                'Instant digital mobile vouchers with instant booking',
                'Flexible cancellation and 100% refund on select activities',
            ],
        },
        'visa': {
            'title': 'Visa Services',
            'tagline': 'Hassle-Free Tourist & Business Visas',
            'description': 'Simplifying the visa process for over 50 destinations worldwide with door-step document pickup, expert verification, and end-to-end tracking.',
            'icon': 'travel/images/icon_visa.svg',
            'features': [
                '99.2% visa approval assistance rate',
                'Doorstep document collection and return',
                'Dedicated visa specialist assigned to your application',
                'Real-time status updates via SMS and email',
            ],
        },
        'forex': {
            'title': 'Forex Card & Currency',
            'tagline': 'Multi-Currency Travel Cards & Foreign Cash',
            'description': 'Get zero-markup multi-currency travel cards and genuine foreign currency delivered directly to your doorstep with live interbank exchange rates.',
            'icon': 'travel/images/icon_forex.svg',
            'features': [
                'Zero foreign exchange markup on card transactions',
                'Doorstep delivery within 24 hours in major cities',
                'Lock in live exchange rates immediately with no hidden fees',
                'Accepted at over 30 million merchant stores worldwide',
            ],
        },
        'insurance': {
            'title': 'Travel Insurance',
            'tagline': 'Comprehensive Protection for Every Trip',
            'description': 'Travel with total peace of mind. Complete coverage for medical emergencies, flight cancellations, baggage loss, and trip interruptions.',
            'icon': 'travel/images/icon_insurance.svg',
            'features': [
                'Cashless hospitalization in thousands of hospitals globally',
                'Full reimbursement for flight cancellations and delays',
                'Baggage loss, theft, and delay compensation',
                '24/7 dedicated worldwide emergency assistance',
            ],
        },
        'trains': {
            'title': 'Trains',
            'tagline': 'IRCTC Authorized Train Ticket Booking',
            'description': 'Seamless Indian Railways train bookings with instant PNR status, live running tracking, and zero payment gateway charges.',
            'icon': 'travel/images/icon_trains.svg',
            'features': [
                'Official IRCTC authorized booking partner',
                'Instant PNR status and live train tracking',
                'Tatkal ticket booking support',
                'Fast refunds on ticket cancellations',
            ],
        },
        'cabs': {
            'title': 'Cabs & Taxis',
            'tagline': 'Intercity Drops, Round Trips & Airport Transfers',
            'description': 'Book clean, chauffeur-driven outstation and local taxis with transparent pricing and zero surge fees.',
            'icon': 'travel/images/icon_cabs.svg',
            'features': [
                'Clean, sanitized, and well-maintained cabs',
                'Chauffeur-driven with verified professional drivers',
                'Transparent all-inclusive rates (tolls and taxes included)',
                'Flexible pickup times with 24/7 road assistance',
            ],
        },
        'homestays': {
            'title': 'Villas & Homestays',
            'tagline': 'Handpicked Private Homes, Cottages & Farmstays',
            'description': 'Escape to private villas with swimming pools, mountain cottages, and heritage homestays curated for families and weekend getaways.',
            'icon': 'travel/images/icon_villas.svg',
            'features': [
                'Entire private homes with exclusive access',
                'Private swimming pools, gardens, and BBQ areas',
                'Caretaker on-site with authentic home-cooked meals',
                'Pet-friendly options across top holiday destinations',
            ],
        },
    }

    # default if service not found
    return services_data.get(service_key, {
        'title': default_title,
        'tagline': 'We are working on bringing this service to you',
        'description': 'This feature is currently under active development and will be available soon.',
        'icon': 'travel/images/icon_hotels.svg',
        'features': [
            'Seamless booking experience',
            'Exclusive member launch discounts',
            'Instant digital confirmations',
            '24/7 customer support',
        ],
    })


# ---------- main pages ----------

def home(request):
    # home page
    today, _ = get_today_and_tomorrow()
    return render(request, 'travel/home.html', {
        'today': today,
    })


def coming_soon(request, service_key):
    # coming soon page for services that are not ready yet
    service = get_coming_soon_details(service_key)
    notified = False
    email = ''

    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        if email:
            notified = True
    elif request.GET.get('notified'):
        email = request.GET.get('email', '').strip()
        notified = True

    return render(request, 'travel/coming_soon.html', {
        'service': service,
        'notified': notified,
        'email': email,
    })


def service_page(request, page_title):
    # show coming soon page using a page title
    key = page_title.lower().replace(' & ', '_').replace(' ', '_')
    service = get_coming_soon_details(key, default_title=page_title)
    return render(request, 'travel/coming_soon.html', {
        'service': service,
    })


def offers(request):
    # offers page
    return service_page(request, 'Exclusive Offers')


# ---------- login / signup / logout ----------

def ensure_demo_user():
    # create demo user if it does not exist
    if not User.objects.filter(username='demo').exists():
        User.objects.create_user(username='demo', password='demo123', first_name='Demo User')


def user_login(request):
    # login page
    ensure_demo_user()

    next_url = request.GET.get('next', request.POST.get('next', ''))
    mode = request.GET.get('mode', 'login')
    error = None
    message = None

    if request.GET.get('forgot'):
        message = 'Password recovery link has been simulated. You can log in using demo / demo123.'

    if request.method == 'POST':
        username_input = request.POST.get('username', '').strip()
        password_input = request.POST.get('password', '').strip()

        if not username_input or not password_input:
            error = 'Please enter both username/email and password.'
        else:
            # try username first
            user = authenticate(request, username=username_input, password=password_input)
            if user is None:
                # then try email
                matching_user = User.objects.filter(email__iexact=username_input).first()
                if matching_user:
                    user = authenticate(request, username=matching_user.username, password=password_input)

            if user is not None:
                django_login(request, user)
                return redirect(next_url if next_url else 'home')
            else:
                error = 'Invalid credentials. Please verify your username and password.'

        return render(request, 'travel/login.html', {
            'mode': 'login',
            'username': username_input,
            'error': error,
            'message': message,
            'next_url': next_url,
        })

    return render(request, 'travel/login.html', {
        'mode': mode,
        'error': error,
        'message': message,
        'next_url': next_url,
    })


def user_signup(request):
    # signup page
    next_url = request.GET.get('next', request.POST.get('next', ''))
    error = None

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()

        if not username or not password:
            error = 'Please fill out all required fields.'
        elif len(password) < 6:
            error = 'Password must be at least 6 characters long.'
        elif password != confirm_password:
            error = 'Passwords do not match. Please re-enter.'
        elif User.objects.filter(username__iexact=username).exists():
            error = f'Username "{username}" is already taken. Please choose another.'
        else:
            # Create user
            first_name = full_name.split()[0] if full_name else username
            user = User.objects.create_user(
                username=username,
                password=password,
                first_name=first_name,
            )
            django_login(request, user)
            return redirect(next_url if next_url else 'home')

        return render(request, 'travel/login.html', {
            'mode': 'signup',
            'full_name': full_name,
            'username': username,
            'error': error,
            'next_url': next_url,
        })

    return render(request, 'travel/login.html', {
        'mode': 'signup',
        'next_url': next_url,
    })


def user_logout(request):
    # logout and go back to home
    django_logout(request)
    return redirect('home')


# ---------- bookings / my trips ----------

def get_current_or_demo_user(request):
    # logged in user, or demo user if not logged in
    if request.user.is_authenticated:
        return request.user
    ensure_demo_user()
    return User.objects.get(username='demo')


def seed_sample_bookings_if_empty(user):
    # add two sample bookings for a new user
    if not Booking.objects.filter(user=user).exists():
        today, tomorrow = get_today_and_tomorrow()
        Booking.objects.create(
            user=user,
            service_type='flight',
            title='IndiGo 6E-2134 (New Delhi → Mumbai)',
            travel_date=date.today() + timedelta(days=5),
            passenger_name=user.get_full_name() or user.username.capitalize(),
            passenger_email=user.email or 'demo@makemytrip.com',
            passenger_phone='+91 98765 43210',
            special_request='Window seat requested',
            total_price=4500,
            status='confirmed',
        )
        Booking.objects.create(
            user=user,
            service_type='hotel',
            title='The Grand Goa Resort & Luxury Spa',
            travel_date=date.today() + timedelta(days=12),
            passenger_name=user.get_full_name() or user.username.capitalize(),
            passenger_email=user.email or 'demo@makemytrip.com',
            passenger_phone='+91 98765 43210',
            special_request='Late check-in around 6:00 PM',
            total_price=11500,
            status='confirmed',
        )


def my_trips(request):
    # list bookings of the user, can filter by type
    current_user = get_current_or_demo_user(request)
    seed_sample_bookings_if_empty(current_user)

    service_filter = request.GET.get('type', 'all').strip().lower()
    bookings = Booking.objects.filter(user=current_user)

    if service_filter and service_filter != 'all':
        bookings = bookings.filter(service_type=service_filter)

    # counts for the tabs
    all_count = Booking.objects.filter(user=current_user).count()
    flight_count = Booking.objects.filter(user=current_user, service_type='flight').count()
    hotel_count = Booking.objects.filter(user=current_user, service_type='hotel').count()
    holiday_count = Booking.objects.filter(user=current_user, service_type='holiday').count()
    train_count = Booking.objects.filter(user=current_user, service_type='train').count()

    context = {
        'bookings': bookings,
        'current_type': service_filter,
        'all_count': all_count,
        'flight_count': flight_count,
        'hotel_count': hotel_count,
        'holiday_count': holiday_count,
        'train_count': train_count,
        'booked_success': request.GET.get('booked'),
        'updated_success': request.GET.get('updated'),
        'cancelled_success': request.GET.get('cancelled'),
        'current_user': current_user,
    }
    return render(request, 'travel/my_trips.html', context)


def book_service(request):
    # booking form, saves the booking on submit
    current_user = get_current_or_demo_user(request)
    today, tomorrow = get_today_and_tomorrow()

    if request.method == 'POST':
        service_type = request.POST.get('service_type', 'hotel').strip()
        title = request.POST.get('title', 'Trip Booking').strip()
        travel_date_str = request.POST.get('travel_date', today).strip()
        passenger_name = request.POST.get('passenger_name', '').strip()
        passenger_email = request.POST.get('passenger_email', '').strip()
        passenger_phone = request.POST.get('passenger_phone', '').strip()
        special_request = request.POST.get('special_request', '').strip()
        price_val = request.POST.get('price', '0').replace('₹', '').replace(',', '').strip()

        try:
            total_price = int(price_val)
        except ValueError:
            total_price = 0

        # Save to database
        Booking.objects.create(
            user=current_user,
            service_type=service_type,
            title=title,
            travel_date=travel_date_str,
            passenger_name=passenger_name or current_user.username,
            passenger_email=passenger_email or current_user.email,
            passenger_phone=passenger_phone,
            special_request=special_request,
            total_price=total_price,
            status='confirmed',
        )
        return redirect('/my-trips/?booked=1')

    # prefill form from url params
    service_type = request.GET.get('service_type', 'hotel')
    title = request.GET.get('title', 'Selected Travel Service')
    price = request.GET.get('price', '3,500')
    travel_date = request.GET.get('date', tomorrow)

    context = {
        'service_type': service_type,
        'title': title,
        'price': price,
        'travel_date': travel_date,
        'default_name': current_user.get_full_name() or current_user.username.capitalize(),
        'default_email': current_user.email,
    }
    return render(request, 'travel/book_service.html', context)


def edit_trip(request, booking_id):
    # edit a booking
    current_user = get_current_or_demo_user(request)
    booking = get_object_or_404(Booking, id=booking_id, user=current_user)

    if request.method == 'POST':
        booking.passenger_name = request.POST.get('passenger_name', booking.passenger_name).strip()
        booking.passenger_phone = request.POST.get('passenger_phone', booking.passenger_phone).strip()
        booking.passenger_email = request.POST.get('passenger_email', booking.passenger_email).strip()
        new_date = request.POST.get('travel_date', '').strip()
        if new_date:
            booking.travel_date = new_date
        booking.special_request = request.POST.get('special_request', '').strip()
        booking.save()
        return redirect('/my-trips/?updated=1')

    return render(request, 'travel/edit_trip.html', {'booking': booking})


def cancel_trip(request, booking_id):
    # cancel or delete a booking
    current_user = get_current_or_demo_user(request)
    booking = get_object_or_404(Booking, id=booking_id, user=current_user)

    if request.method == 'POST':
        action = request.POST.get('action', 'cancel')
        if action == 'delete':
            booking.delete()
        else:
            booking.status = 'cancelled'
            booking.save()
        return redirect('/my-trips/?cancelled=1')

    return render(request, 'travel/cancel_trip.html', {'booking': booking})


# ---------- hotels ----------

def hotels(request):
    # hotels search page
    today, tomorrow = get_today_and_tomorrow()
    context = {
        'today': today,
        'tomorrow': tomorrow,
        'trending_destinations': get_trending_destinations(),
    }
    return render(request, 'travel/hotels.html', context)


def hotel_results(request):
    # hotel results with filters and sorting
    today, tomorrow = get_today_and_tomorrow()

    # search inputs
    city = request.GET.get('city', 'Goa').strip() or 'Goa'
    checkin = request.GET.get('checkin', today)
    checkout = request.GET.get('checkout', tomorrow)
    rooms = request.GET.get('rooms', '1')
    guests = request.GET.get('guests', '2')

    # filters
    selected_prices = request.GET.getlist('price_category')
    selected_stars = request.GET.getlist('stars')
    selected_ratings = request.GET.getlist('rating')
    selected_amenities = request.GET.getlist('amenity')
    sort_by = request.GET.get('sort', 'recommended')

    # get hotels and apply filters
    all_hotels = get_sample_hotels(city)
    filtered_hotels = filter_and_sort_hotels(
        hotels=all_hotels,
        selected_prices=selected_prices,
        selected_stars=selected_stars,
        selected_ratings=selected_ratings,
        selected_amenities=selected_amenities,
        sort_by=sort_by,
    )

    # context
    context = {
        'city': city,
        'checkin': checkin,
        'checkout': checkout,
        'rooms': rooms,
        'guests': guests,
        'hotels': filtered_hotels,
        'hotel_count': len(filtered_hotels),
        'selected_prices': selected_prices,
        'selected_stars': selected_stars,
        'selected_ratings': selected_ratings,
        'selected_amenities': selected_amenities,
        'sort_by': sort_by,
        'today': today,
        'tomorrow': tomorrow,
    }
    return render(request, 'travel/hotel_results.html', context)


# ---------- flights ----------

def flight_search(request):
    # flight search page
    today, tomorrow = get_today_and_tomorrow()
    context = {
        'today': today,
        'tomorrow': tomorrow,
        'popular_routes': get_popular_flight_routes(),
    }
    return render(request, 'travel/flight_search.html', context)


def flight_results(request):
    # flight results with filters and sorting
    trip_type = request.GET.get('trip_type', 'one_way')
    from_city = request.GET.get('from', 'New Delhi').strip() or 'New Delhi'
    to_city = request.GET.get('to', 'Mumbai').strip() or 'Mumbai'
    departure = request.GET.get('departure', '')
    return_date = request.GET.get('return_date', request.GET.get('return', ''))
    travellers = request.GET.get('travellers', '1')

    # no return date for one way
    if trip_type == 'one_way':
        return_date = ''

    # filters
    selected_stops = request.GET.getlist('stops')
    selected_times = request.GET.getlist('time')
    selected_airlines = request.GET.getlist('airline')
    sort_by = request.GET.get('sort', 'recommended')

    all_flights = get_sample_flights(from_city=from_city, to_city=to_city)
    filtered_flights = filter_and_sort_flights(
        flights=all_flights,
        stops=selected_stops,
        times=selected_times,
        airlines=selected_airlines,
        sort_by=sort_by,
    )

    context = {
        'trip_type': trip_type,
        'from_city': from_city,
        'to_city': to_city,
        'departure': departure,
        'return_date': return_date,
        'travellers': travellers,
        'flights': filtered_flights,
        'flight_count': len(filtered_flights),
        'selected_stops': selected_stops,
        'selected_times': selected_times,
        'selected_airlines': selected_airlines,
        'sort_by': sort_by,
        'today': get_today_and_tomorrow()[0],
    }
    return render(request, 'travel/flights.html', context)


# ---------- holidays and trains ----------

def holidays(request):
    # holiday packages page
    today, tomorrow = get_today_and_tomorrow()
    destination = request.GET.get('destination', '').strip()
    theme = request.GET.get('theme', '').strip()
    from_city = request.GET.get('from_city', 'New Delhi').strip()
    duration = request.GET.get('duration', '').strip()
    travel_date = request.GET.get('date', today)

    packages = get_sample_holiday_packages(
        destination_filter=destination,
        theme_filter=theme,
    )

    context = {
        'today': today,
        'tomorrow': tomorrow,
        'travel_date': travel_date,
        'from_city': from_city,
        'destination': destination,
        'current_theme': theme,
        'duration': duration,
        'packages': packages,
    }
    return render(request, 'travel/holidays.html', context)


def trains(request):
    # trains page - search, pnr status and live status
    today, tomorrow = get_today_and_tomorrow()
    mode = request.GET.get('mode', 'book')
    from_station = request.GET.get('from_station', 'New Delhi (NDLS)').strip()
    to_station = request.GET.get('to_station', 'Varanasi Jn (BSB)').strip()
    travel_date = request.GET.get('date', today)
    train_class = request.GET.get('train_class', '').strip()
    quota = request.GET.get('quota', 'GN').strip()

    # pnr status
    pnr_query = request.GET.get('pnr', '').strip()
    pnr_result = None
    pnr_error = None
    if pnr_query:
        mode = 'pnr'
        if len(pnr_query) == 10 and pnr_query.isdigit():
            pnr_result = {
                'pnr': pnr_query,
                'status': 'CONFIRMED (CNF)',
                'train': '22436 Vande Bharat Exp',
                'coach': 'C4',
                'berth': '24 (Window)',
            }
        else:
            pnr_error = 'Please enter a valid 10-digit IRCTC PNR number.'

    # live train status
    train_num_query = request.GET.get('train_number', '').strip()
    live_result = None
    live_error = None
    if train_num_query:
        mode = 'live'
        live_result = {
            'number': train_num_query,
            'status': 'Running On Time',
            'last_departed': 'Kanpur Central (CNB) at 10:12 AM',
            'next_halt': 'Prayagraj Jn (PRYJ) · Expected at 12:08 PM (Platform 6)',
        }

    train_list = get_sample_trains(
        from_station=from_station,
        to_station=to_station,
    )

    context = {
        'today': today,
        'tomorrow': tomorrow,
        'travel_date': travel_date,
        'from_station': from_station,
        'to_station': to_station,
        'train_class': train_class,
        'quota': quota,
        'trains': train_list,
        'mode': mode,
        'pnr_query': pnr_query,
        'pnr_result': pnr_result,
        'pnr_error': pnr_error,
        'train_num_query': train_num_query,
        'live_result': live_result,
        'live_error': live_error,
    }
    return render(request, 'travel/trains.html', context)
