from django.shortcuts import render,redirect,get_object_or_404
from .models import Food
from django.contrib import messages
from .forms import FoodForm
# Create your views here.

# def food_list(request):
#     foods = Food.objects.all()
#     return render(request, 'foods/food_list.html', {'foods': 'foods'})

def food_list(request):
    foods = Food.objects.all()

    search = request.GET.get('search')
    category = request.GET.get('category')

    if search:
        foods = foods.filter(name__icontains=search)

    if category:
        foods = foods.filter(category=category)

    return render(request, 'foods/food_list.html',
                  {
                      'foods':foods,
                      'search': search,
                      'category': category,
                   }
                  )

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
    

def food_detail(request, pk):
    food = get_object_or_404(Food, pk=pk)

    if request.method == 'POST':
        food.availability = not food.availability
        food.save()

        messages.success(
            request,
            'Food availability updated successfully!'
        )

        return redirect('food_detail', pk=pk)

    return render(
        request,
        'foods/food_detail.html',
        {'food': food}
    )

def update_food(request, pk):
    food = get_object_or_404(Food, pk=pk)

    if request.method == 'POST':
        form = FoodForm(request.POST, instance=food)

        if form.is_valid():
            form.save()
            messages.success(request, 'Food updated successfully!')
            return redirect('food_detail', pk=pk)
    else:
        form = FoodForm(instance=food)

    return render(request, 'foods/food_form.html', {'form': form})


def delete_food(request, pk):
    food = get_object_or_404(Food, pk=pk)

    if request.method == 'POST':
        food.delete()
        messages.success(request, 'Food deleted successfully!')
        return redirect('food_list')

    return render(request, 'foods/food_confirm_delete.html', {'food': food})