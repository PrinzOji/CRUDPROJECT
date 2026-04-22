from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Student
from .forms import UserRegistrationForm, UserLoginForm, StudentForm

# Create your views here.

@login_required(login_url='login')
def index(request):
    """Display all students for the logged-in user"""
    data = Student.objects.filter(user=request.user)
    context = {
        'data': data,
        'user': request.user,
        'total_students': data.count()
    }
    return render(request, 'index.html', context)


@login_required(login_url='login')
def insert(request):
    """Add a new student"""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.user = request.user
            student.save()
            messages.success(request, 'Student added successfully!')
            return redirect('index')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentForm()
    return render(request, 'insert.html', {'form': form})


@login_required(login_url='login')
def updatedata(request, student_id):
    """Update student information"""
    edit = get_object_or_404(Student, id=student_id, user=request.user)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=edit)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('index')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentForm(instance=edit)

    context = {'form': form, 'd': edit}
    return render(request, 'edit.html', context)


@login_required(login_url='login')
def delete(request, student_id):
    """Delete a student"""
    d = get_object_or_404(Student, id=student_id, user=request.user)
    if request.method == 'POST':
        d.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('index')
    return render(request, 'confirm_delete.html', {'student': d})


def signup_view(request):
    """User registration"""
    if request.user.is_authenticated:
        return redirect('index')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome {user.username}! Your account has been created.')
            return redirect('index')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'signup.html', {'form': form})


def login_view(request):
    """User login"""
    if request.user.is_authenticated:
        return redirect('index')
    
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('index')
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()
    
    return render(request, 'login.html', {'form': form})


@login_required(login_url='login')
def logout_view(request):
    """User logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')

