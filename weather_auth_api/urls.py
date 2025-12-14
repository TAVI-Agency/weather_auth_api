from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# This configuration creates the API Documentation page
schema_view = get_schema_view(
   openapi.Info(
      title="Weather API",
      default_version='v1',
      description="API for fetching weather and tracking history",
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Connect our apps here
    path('api/auth/', include('accounts.urls')),
    path('api/weather/', include('weather.urls')),

    # Documentation URL
    path('api/docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
]