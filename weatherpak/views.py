from django.shortcuts import render
from django.contrib import messages
import requests
import datetime

UNSPLASH_ACCESS_KEY = "o5-rjoKKx1xeSuCVsIat6dnO4yxC_lTFiNE-LqXJruo"

def home(request):
    # Get city from POST or default to Lahore
    city = request.POST.get('city', 'lahore')
    
    # Weather API
    weather_url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=1580431bcf837bb86c95aa4480d71e2d'
    weather_params = {'units': 'metric'}

    # Unsplash API to fetch city image
    unsplash_url = f'https://api.unsplash.com/search/photos'
    unsplash_params = {
        'query': city,
        'client_id': UNSPLASH_ACCESS_KEY,
        'orientation': 'landscape',
        'per_page': 1
    }

    # Default image if nothing found
    image_url = "https://via.placeholder.com/1600x900?text=No+Image+Found"

    try:
        # Get image from Unsplash
        img_response = requests.get(unsplash_url, params=unsplash_params).json()
        if img_response.get('results') and len(img_response['results']) > 0:
            image_url = img_response['results'][0]['urls']['regular']

        # Get weather data
        data = requests.get(weather_url, params=weather_params).json()
        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
        day = datetime.date.today()

        return render(request, 'weatherpak/index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'exception_occurred': False,
            'image_url': image_url
        })

    except KeyError:
        # If weather API fails
        exception_occurred = True
        messages.error(request, 'City information is not available to Weather API')
        day = datetime.date.today()

        return render(request, 'weatherpak/index.html', {
            'description': 'snowfall',
            'icon': '01d',
            'temp': 0,
            'day': day,
            'city': 'gilgit',
            'exception_occurred': exception_occurred,
            'image_url': image_url
        })
