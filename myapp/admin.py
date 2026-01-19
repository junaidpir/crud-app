from django.contrib import admin
from myapp.models import Employee

# Register your models here.
admin.site.register(Employee)

def __str__(self):
    return f"{self.first_name} {self.last_name}"