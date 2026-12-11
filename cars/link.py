from django.urls import path
from . import views

urlpatterns = [
    path('cars_list/', views.CarListView.as_view(), name='cars'),
]