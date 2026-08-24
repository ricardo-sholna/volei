from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def index(request):
    """View para a página inicial"""
    return render(request, 'index.html')

def about(request):
    """View para a página sobre"""
    return render(request, 'about.html')
