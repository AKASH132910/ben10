from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from .models import Customer

# Create your views here.
from django.http import HttpResponse

def index(request):
    return HttpResponse("wl")