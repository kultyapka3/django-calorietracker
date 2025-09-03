from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Food, Consume

@login_required
def home(request):
    if request.method == 'POST':
        food_name = request.POST.get('food_consumed')

        if food_name:
            food = get_object_or_404(Food, name=food_name)
            Consume.objects.create(user=request.user, food_consumed=food)
        return redirect('home')

    today = timezone.now().date()
    consumed_food = Consume.objects.filter(
        user=request.user,
        date__date=today
    ).select_related('food_consumed')

    foods = Food.objects.all()

    total_carbs = sum(c.food_consumed.carbs for c in consumed_food)
    total_protein = sum(c.food_consumed.protein for c in consumed_food)
    total_fats = sum(c.food_consumed.fats for c in consumed_food)
    total_calories = sum(c.food_consumed.calories for c in consumed_food)

    calorie_goal = 2000
    calorie_percentage = (total_calories / calorie_goal) * 100 if total_calories > 0 else 0

    context = {
        'foods': foods,
        'consumed_food': consumed_food,
        'total_carbs': round(total_carbs),
        'total_protein': round(total_protein),
        'total_fats': round(total_fats),
        'total_calories': round(total_calories),
        'calorie_percentage': round(calorie_percentage)
    }

    return render(request, 'index.html', context)


@login_required
def delete_consume(request, id):
    consumed_food = get_object_or_404(Consume, id=id, user=request.user)

    if request.method == 'POST':
        consumed_food.delete()
    return redirect('home')