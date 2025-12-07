# Create your views here.
from django.shortcuts import render


def home(request):
    return render(request, 'templates/index.html')


def task(request):
    return render(request, 'templates/static_handler.html')