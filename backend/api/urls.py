# api/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('get-hospital/', views.disease_to_hospital, name='get_hospital'),
    path('submit-alert/', views.submit_alert, name='submit_alert'),  # ✅ This is the exact URL
]
