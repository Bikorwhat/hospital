from django.contrib import admin

from .models import Department, Doctor, UserRegistration

# Register your models here.
admin.site.register(Department)
admin.site.register(Doctor)
admin.site.register(UserRegistration)