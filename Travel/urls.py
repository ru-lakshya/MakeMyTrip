
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('offers/', views.offers, name='offers'),

    path('my-trips/', views.my_trips, name='my_trips'),
    path('my-trips/<int:booking_id>/edit/', views.edit_trip, name='edit_trip'),
    path('my-trips/<int:booking_id>/cancel/', views.cancel_trip, name='cancel_trip'),
    path('book/', views.book_service, name='book_service'),

    path('login/', views.user_login, name='login'),
    path('signup/', views.user_signup, name='signup'),
    path('logout/', views.user_logout, name='logout'),

    path('flights/', views.flight_search, name='flights'),

    path('hotels/', views.hotels, name='hotels'),
    path('hotels/results/', views.hotel_results, name='hotel_results'),

    path('homestays/', views.coming_soon,
         {'service_key': 'homestays'}, name='homestays'),

    path('holidays/', views.holidays, name='holidays'),

    path('trains/', views.trains, name='trains'),

    path('buses/', views.coming_soon,
         {'service_key': 'buses'}, name='buses'),

    path('cabs/', views.coming_soon,
         {'service_key': 'cabs'}, name='cabs'),

    path('tours/', views.coming_soon,
         {'service_key': 'tours'}, name='tours'),

    path('visa/', views.coming_soon,
         {'service_key': 'visa'}, name='visa'),

    path('forex/', views.coming_soon,
         {'service_key': 'forex'}, name='forex'),

    path('insurance/', views.coming_soon,
         {'service_key': 'insurance'}, name='insurance'),

    path('flights/results/', views.flight_results,
         name='flight_results'),
]
