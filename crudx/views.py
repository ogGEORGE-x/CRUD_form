from django.shortcuts import render, redirect
from .forms import EmployeeForm
from .models import Employee

# Create your views here. 
# This code defines the views for a CRUD application that manages employee records. It includes functions to create, read, update, and delete employee records using Django's forms and models. Each function corresponds to a specific URL pattern defined in the urls.py file, allowing users to interact with the application through a web interface.
def index(request):    
    return render(request, 'index.html') 

def createEmp(request):     
    if request.method == "POST":    
        form = EmployeeForm(request.POST)    
        if form.is_valid():    
            form.save()    
            return redirect('show')    
    else:    
        form = EmployeeForm()    
    return render(request, 'add.html', {'form': form}) 

def show(request):    
    employees = Employee.objects.all()    
    return render(request, "show.html", {'employees': employees})

def edit(request, id):    
    employee = Employee.objects.get(id=id)    
    return render(request, 'edit.html', {'employee': employee})    

def update(request, id):    
    employee = Employee.objects.get(id=id)    
    if request.method == 'POST':    
        form = EmployeeForm(request.POST, instance=employee)    
        if form.is_valid():    
            form.save()    
            return redirect('show')    
    return render(request, 'edit.html', {'employee': employee})   
 
def delete(request, id):    
    employee = Employee.objects.get(id=id)    
    if request.method == 'POST':    
        employee.delete()    
        return redirect('show')    
    return render(request, 'delete.html', {'employee': employee}) 
