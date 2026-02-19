from django.urls import path
from .views import home, sevinch, about

urlpatterns = [
    path('home/',home,name='home'),
    path('sevinch/',sevinch,name='sevinch'),
    path('about/',about,name='about'),
]
