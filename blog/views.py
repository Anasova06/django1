from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')
def sevinch(request):
    return render(request,'sevinch.html')
def about(request):
    return render(request,'about.html')