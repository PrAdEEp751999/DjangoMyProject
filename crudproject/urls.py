from django.urls import path
from . import views

urlpatterns = [
    path('home/',views.home,name = 'home'),
    path('about/',views.about,name = 'about'),
    path('contact/',views.contact,name = 'contact'),
    path('add/', views.employeesAdd, name='employeesAdd'),
    path('employees/', views.employees, name='employees'),
    path('employees/delete/<int:id>/', views.DeleteEmployees, name='DeleteEmployees'),
    path('employees/update/<int:id>/', views.UpdateEmployees, name='UpdateEmployees'),
]