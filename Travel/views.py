from datetime import date, timedelta
from django.shortcuts import render


# ---------- helper functions ----------

def get_today_and_tomorrow():
    # today and tomorrow as YYYY-MM-DD strings (used for date inputs)
    today = date.today()
    tomorrow = today + timedelta(days=1)
    return today.isoformat(), tomorrow.isoformat()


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
