from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def write_diary(request):
    return render(request, 'write_diary.html')