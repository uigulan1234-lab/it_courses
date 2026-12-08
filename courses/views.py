from django.shortcuts import get_object_or_404, render

from .models import Course


def home(request):
    courses = Course.objects.filter(is_active=True)
    return render(request, "courses/home.html", {"courses": courses})


def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk, is_active=True)
    return render(request, "courses/detail.html", {"course": course})
