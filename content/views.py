from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hush kelibsiz blog proyektimizga")

def posts(request):
    return HttpResponse("Xabarlar roʻyxati shu yerda koʻrsatiladi")


# Create your views here.
