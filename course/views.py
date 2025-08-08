from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Course

def course_list(request):
    category = request.GET.get('category')
    level = request.GET.get('level')

    courses = Course.objects.all()

    if category:
        courses = courses.filter(category=category)
    if level:
        courses = courses.filter(level=level)

    paginator = Paginator(courses, 5)  # Show 5 per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Course.CATEGORY_CHOICES
    levels = Course.LEVEL_CHOICES

    context = {
        'page_obj': page_obj,
        'categories': categories,
        'levels': levels,
        'selected_category': category,
        'selected_level': level,
    }
    return render(request, 'course/course_list.html', context)

