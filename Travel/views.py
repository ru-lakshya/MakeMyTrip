from datetime import date, timedelta
from django.shortcuts import render


# ---------- helper functions ----------

def get_today_and_tomorrow():
    # today and tomorrow as YYYY-MM-DD strings (used for date inputs)
    today = date.today()
    tomorrow = today + timedelta(days=1)
    return today.isoformat(), tomorrow.isoformat()


# ---------- main pages ----------

def home(request):
    # home page
    today, _ = get_today_and_tomorrow()
    return render(request, 'travel/home.html', {
        'today': today,
    })


def service_page(request, page_title):
    # simple placeholder page till the real pages are made
    return render(request, 'travel/service.html', {
        'page_title': page_title
    })
