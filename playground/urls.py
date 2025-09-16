from django.contrib import admin
from django.urls import path, include  
from dashboard import views as dashboard_views    # remember this step



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Basics.urls')),  
    path('dashboard/', include('dashboard.urls')),  
     path('base/', dashboard_views.base, name='base'),   # remember this step

    ]




