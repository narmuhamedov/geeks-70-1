from django.urls import path
from . import views

urlpatterns = [
    path('cars_list/', views.car_list_view, name='cars'),
]