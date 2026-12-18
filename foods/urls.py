from django.urls import path
from . import views

urlpatterns = [
    path('foods/', views.food_list, name='food_list'),
    path('foods/add/',views.add_food,name='add_food'),
]