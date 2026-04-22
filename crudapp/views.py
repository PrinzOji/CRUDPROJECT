from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# Create your views here.

def index(request):
    data = Student.objects.all()
    return render(request, 'index.html', {'data': data})


def insert(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        Student.objects.create(name=name, email=email, age=age, gender=gender)
        return redirect('index')
    return redirect('index')


def updatedata(request, student_id):
    edit = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        edit.name = request.POST.get('name')
        edit.email = request.POST.get('email')
        edit.age = request.POST.get('age')
        edit.gender = request.POST.get('gender')
        edit.save()
        return redirect('index')

    context = {'d': edit}
    return render(request, 'edit.html', context)


def delete(request, student_id):
    d = get_object_or_404(Student, id=student_id)
    d.delete()
    return redirect('index')


def login_view(request):
    if request.method == 'POST':
        return redirect('index')
    return render(request, 'login.html')


def signup_view(request):
    if request.method == 'POST':   
        return redirect('login')
    return render(request, 'signup.html')

