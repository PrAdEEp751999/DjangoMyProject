from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.template import loader
from .models import Employee
from django.db.models import Q


def home(request):
    template = loader.get_template("home.html")
    return HttpResponse(template.render())


def about(request):
    template = loader.get_template("about.html")
    return HttpResponse(template.render())


def contact(request):
    template = loader.get_template("contact.html")
    return HttpResponse(template.render())


def employeesAdd(request):                 # Get data from the form
    if request.method == "POST":
        Employee_id = request.POST.get("Employee_id")
        Employee_Name = request.POST.get("Employee_Name")
        Department = request.POST.get("Department")
        Employee_salary = request.POST.get("Employee_salary")
        Email_ID = request.POST.get("Email_ID")
        Phone_Number = request.POST.get("Phone_Number")

        Employee.objects.create(                 #Save the data to the database
            Employee_id=Employee_id,
            Employee_Name=Employee_Name,
            Department=Department,
            Employee_salary = Employee_salary,
            Email_ID=Email_ID,
            Phone_Number=Phone_Number,
        )
        return redirect("/employees/")

    context = {                                 #Handle GET request (form display)
        "employee": {
            "Employee_id": "",
            "Employee_Name": "",
            "Department": "",
            "Employee_salary":"",
            "Email_ID": "",
            "Phone_Number": ""
        }
    }

    template = loader.get_template("employee_add.html")
    return HttpResponse(template.render(context, request))



def employees(request):
    query = request.GET.get('search')
    if query:
        employees_data = Employee.objects.filter(
            Q(Employee_id__icontains=query) |
            Q(Employee_Name__icontains=query) |
            Q(Department__icontains=query) |
            Q(Email_ID__icontains=query) |
            Q(Phone_Number__icontains=query)
        )
    else:
        employees_data = Employee.objects.all()

    context = {
        "all_employees": employees_data,
        "query": query or ""
    }

    template = loader.get_template("employee.html")
    return HttpResponse(template.render(context, request))


def DeleteEmployees(request, id):
    select_employee = Employee.objects.get(id=id)
    select_employee.delete()
    return redirect("/employees/")


def UpdateEmployees(request, id):
    select_employee = Employee.objects.get(id=id)

    context = {                                                            #context - This code prefilled Values
        "employee": {
            "Employee_id": select_employee.Employee_id,
            "Employee_Name": select_employee.Employee_Name,
            "Department": select_employee.Department,
            "Email_ID": select_employee.Email_ID,
            "Employee_salary":select_employee.Employee_salary,
            "Phone_Number": select_employee.Phone_Number,
        }
    }

    if request.method == "POST":
        select_employee.Employee_id = request.POST.get("Employee_id")
        select_employee.Employee_Name = request.POST.get("Employee_Name")
        select_employee.Department = request.POST.get("Department")
        select_employee.Email_ID = request.POST.get("Email_ID")
        select_employee.Employee_salary = request.POST.get("Employee_salary")
        select_employee.Phone_Number = request.POST.get("Phone_Number")
        select_employee.save()
        return redirect("/employees/")

   

    template = loader.get_template("employee_add.html")
    return HttpResponse(template.render(context, request))

