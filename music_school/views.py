from django.shortcuts import render

from .models import Direction, Group

def direction_list(request):
    directions = Direction.objects.all()
    groups = Group.objects.all()

    # Получаем параметры фильтра из URL
    selected_direction_id = request.GET.get('direction')
    selected_year = request.GET.get('year')

    # Фильтрация по направлению
    if selected_direction_id:
        groups = groups.filter(direction_id=selected_direction_id)
    # Фильтрация по году обучения
    if selected_year:
        groups = groups.filter(year_of_study=selected_year)

    context = {
        'directions': directions,
        'groups': groups,
        'selected_direction_id': selected_direction_id,
        'selected_year': selected_year,
    }
    return render(request, 'directions/direction_list.html', context)
# Create your views here.
