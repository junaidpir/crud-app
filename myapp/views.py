from django.shortcuts import redirect, render
from myapp.models import Employee
from myapp.forms import EmployeeForm

# Create your views here.
def view1(request):
    employees = Employee.objects.all()
    d = {"employees": employees}

    return render(request, 'myapp/employee_list.html', d)

def insert_view(request):
    f = EmployeeForm()
    if request.method == "POST":
        f = EmployeeForm(request.POST)
        if f.is_valid():
            f.save()
        return redirect('/')
    return render(request, 'myapp/insert.html', {'form': f})


def update_view(request, id):
    e = Employee.objects.get(id=id)
    f = EmployeeForm(instance=e)

    if request.method == "POST":
        f = EmployeeForm(request.POST, instance=e)
        if f.is_valid():
            f.save()
        return redirect('/')

    return render(request, 'myapp/update.html', {'form': f})


def delete_view(request, id):
    e= Employee.objects.get(id=id)
    e.delete()
    return redirect('/')