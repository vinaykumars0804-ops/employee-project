from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from .models import Employee
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('login')

# Register
def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        User.objects.create_user(username=username, password=password)
        return redirect('login')
    return render(request, 'register.html')

# Login

def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'login.html')

# Home

def home(request):
    data = Employee.objects.all()
    return render(request, 'home.html', {'data': data})

# Add Employee

@login_required
def add_employee(request):
    if request.method == "POST":
        Employee.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            Designation=request.POST['Designation'],
            Salary=request.POST['Salary']
        )
        return redirect('home')
    return render(request, 'add.html')

# Edit Employee
@login_required
def edit_employee(request, id):
    emp = Employee.objects.get(id=id)
    if request.method == "POST":
        emp.name = request.POST['name']
        emp.email = request.POST['email']
        emp.Designation = request.POST['Designation']
        emp.Salary = request.POST['Salary']
        emp.save()
        return redirect('home')
    return render(request, 'edit.html', {'emp': emp})

# Delete Employee

@login_required
def delete_employee(request, id):
    emp = Employee.objects.get(id=id)
    emp.delete()
    return redirect('home')


def logout_view(request):
    logout(request)
    return redirect('login')
