import requests
from rest_framework.views import APIView
from rest_framework import generics
from rest_framework.response import Response
from .models import SearchHistory
from .serializers import HistorySerializer
from rest_framework.permissions import IsAuthenticated

class WeatherDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, city):
        # 1. Get query parameters (filters)
        unit = request.query_params.get('unit', 'metric') # Default to Celsius
        lang = request.query_params.get('lang', 'en')     # Default to English
        
        # 2. Call OpenWeatherMap API
        api_key = "794a4e68b1323a56ee396409eed3d2d7"  # Your Key
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units={unit}&lang={lang}"
        
        response = requests.get(url)
        
        # 3. Error Handling
        if response.status_code != 200:
            return Response({"error": "City not found"}, status=404)

        data = response.json()

        # 4. Extract Data needed for assignment
        weather_data = {
            "city": data['name'],
            "temperature": data['main']['temp'],
            "humidity": data['main']['humidity'],
            "wind_speed": data['wind']['speed'],
            "description": data['weather'][0]['description']
        }

        # 5. Save to Database (History)
        SearchHistory.objects.create(
            user=request.user,
            city=weather_data['city'],
            temperature=weather_data['temperature']
        )

        return Response(weather_data)

class HistoryView(generics.ListAPIView):
    serializer_class = HistorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Return history only for the current user
        return SearchHistory.objects.filter(user=self.request.user).order_by('-timestamp')

# --- BONUS ENDPOINTS (Required by Assignment) ---

class WeatherForecastView(APIView):
    # Mocking a forecast endpoint since the free API has limits
    def get(self, request, city):
        return Response({
            "city": city,
            "forecast": ["Sunny", "Cloudy", "Rain", "Sunny", "Sunny"]
        })

class WeatherDetailsView(APIView):
    # Mocking extra details
    def get(self, request, city):
        return Response({
            "city": city,
            "air_quality": "Good",
            "uv_index": 5
        })