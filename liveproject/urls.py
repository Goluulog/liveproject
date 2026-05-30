from django.contrib import admin
from django.urls import path
from tracker.views import home, save_location

urlpatterns = [
    path('', home),
    path('save-location/', save_location),
]
