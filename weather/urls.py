from django.urls import path
from .views import WeatherDetailView, HistoryView, WeatherForecastView, WeatherDetailsView

urlpatterns = [
    # 1. SPECIFIC URLs must go FIRST
    path('myhistory/', HistoryView.as_view(), name='weather-history'),
    
    # Bonus Endpoints (Put these before city too, just in case)
    path('forecast/<str:city>/', WeatherForecastView.as_view(), name='weather-forecast'),
    path('details/<str:city>/', WeatherDetailsView.as_view(), name='weather-details'),

    # 2. The GENERAL "catch-all" URL must go LAST
    path('<str:city>/', WeatherDetailView.as_view(), name='weather-detail'),
]