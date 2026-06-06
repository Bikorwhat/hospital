from django.db import models

# Create your models here.
class Department(models.Model):
    department_name = models.CharField(max_length=50)
    def __str__(self):
        return self.department_name

class Doctor(models.Model):
    doctor_name = models.CharField(max_length=50)
    department = models.ForeignKey(Department, on_delete=models.PROTECT)
    def __str__(self):
        return self.doctor_name
    
class UserRegistration(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    age = models.IntegerField()
    address = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=10)
    ENTRY_CHOICES = [
        ('Normal', 'Normal'),
        ('Emergency', 'Emergency'),
        ('OPD', 'OPD'),
    ]
    entry_type = models.CharField(max_length=10, choices=ENTRY_CHOICES)
    department = models.ForeignKey(Department, on_delete=models.PROTECT)
    date=models.DateTimeField(auto_now_add=True)
