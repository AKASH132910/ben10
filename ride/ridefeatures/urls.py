from django.urls import path
from . import views               #here we are importing the data from the views.py so we used views

urlpatterns =[
  path("",views.index,name="index")
]
