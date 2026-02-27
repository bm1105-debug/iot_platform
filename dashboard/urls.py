from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    # Home page
    path('', views.home, name='home'),
    
    # API endpoint for receiving IoT data
    path('api/data/', views.receive_data, name='receive_data'),
    
    # API endpoint for latest data
    path('api/latest-data/', views.get_latest_data, name='latest_data'),
    
    # Dashboard view
    path('dashboard/', views.view_dashboard, name='view_dashboard'),
]
