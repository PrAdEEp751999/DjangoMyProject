from django.db import models


class Employee(models.Model):
    
    Employee_id = models.IntegerField()
    Employee_Name = models.CharField(max_length=255)
    Department = models.CharField(max_length=255)
    Employee_salary = models.FloatField(null=True, blank=True)
    Email_ID = models.EmailField()
    Phone_Number = models.IntegerField()
''
