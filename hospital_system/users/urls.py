
from .views import register_patient, register_doctor, register_department
from django.urls import path


urlpatterns=[
    path('patient', register_patient),
    path('department', register_department),
    path('doctor', register_doctor),
]