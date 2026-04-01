from django.shortcuts import render

def home(request):
    return render(request, 'myapp/home.html')

def about(request):
    return render(request, 'myapp/about.html')

def courses(request):
    return render(request, 'myapp/courses.html')

def facilities(request):
    return render(request, 'myapp/facilities.html')

def contact(request):
    return render(request, 'myapp/contact.html')
