from django.shortcuts import render,redirect
from .models import Food
from django.contrib import messages
from .forms import FoodForm
# Create your views here.

# def food_list(request):
#     foods = Food.objects.all()
#     return render(request, 'foods/food_list.html', {'foods': 'foods'})

def food_list(request):
    foods = Food.objects.all()
    return render(request, 'food_list.html',{'foods':foods})

def add_food(request):
    if request.method == 'POST':
        form = FoodForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Food added successfully!')
            return redirect('food_list')
    else:
        form = FoodForm()

    return render(request, 'foods/food_form.html', {'form': form})  
    
 

