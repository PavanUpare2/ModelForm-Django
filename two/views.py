from django.shortcuts import render

# Create your views here.
from .models import Blog

def blog1(request):
    blo = Blog.objects.all()
    return render(request, "blo.html", {'blo':blo})