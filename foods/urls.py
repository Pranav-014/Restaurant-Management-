from django.urls import path
from . import views

urlpatterns = [
    path('foods/', views.food_list, name='food_list'),
    path('foods/add/',views.add_food,name='add_food'),
    path('foods/<int:pk>/', views.food_detail, name='food_detail'),
    path('foods/<int:pk>/edit/', views.update_food, name='food_update'),
    path('foods/<int:pk>/delete/', views.delete_food, name='food_delete'),
]