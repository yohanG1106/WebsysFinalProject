from django.http import HttpResponse
from django.shortcuts import render

def detail(request, item_id):
    return HttpResponse(f"<h1>Item number {item_id}</h1>")

def home(request):
    return render(request, 'scholarships/home.html')

def about(request):
    return HttpResponse(
        "<h1>About IskoNek</h1>"
        "<p>IskoNek connects Filipino students with scholarship "
        "opportunities and the sponsors who fund them.</p>"
        "<p><a href='/'>Back to home</a></p>"
    )