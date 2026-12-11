from django.shortcuts import render

# Create your views here.


def home(request):
    return render(request, "portal/home.html")


def about(request):
    return render(request, "portal/about.html")
