from django.http import HttpResponse, Http404
from django.shortcuts import render

def home(request):
    return render(request, 'scholarships/home.html')

def about(request):
    return HttpResponse(
        "<h1>About IskoNek</h1>"
        "<p>IskoNek connects Filipino students with scholarship "
        "opportunities and the sponsors who fund them.</p>"
        "<p><a href='/'>Back to home</a></p>"
    )

def detail(request, item_id):
    if item_id > 100:
        raise Http404("Scholarship not found")
    return render(request, 'scholarships/detail.html', {'item_id': item_id})