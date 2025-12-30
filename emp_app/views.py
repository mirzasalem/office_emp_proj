from django.shortcuts import render, HttpResponse, redirect
from .models import Employee, Role, Department
from datetime import datetime
from django.db.models import Q


def index(request):
    return render(request, 'index.html')


def all_emp(request):
    emps = Employee.objects.all()
    context = {
        'emps': emps
    }
    return render(request, 'all_emp.html', context)


def add_emp(request):
    if request.method == 'POST':
        try:
            first_name = request.POST.get('first_name')
            last_name = request.POST.get('last_name')
            salary = int(request.POST.get('salary'))
            bonus = int(request.POST.get('bonus'))
            phone = int(request.POST.get('phone'))
            dept_id = int(request.POST.get('dept'))
            role_id = int(request.POST.get('role'))

            new_emp = Employee(
                first_name=first_name,
                last_name=last_name,
                salary=salary,
                bonus=bonus,
                phone=phone,
                dept_id=dept_id,
                role_id=role_id,
                hire_date=datetime.now()
            )
            new_emp.save()
            return redirect('all_emp')

        except Exception as e:
            return HttpResponse(f"Error occurred: {e}")

    else:
        context = {
            'roles': Role.objects.all(),
            'depts': Department.objects.all()
        }
        return render(request, 'add_emp.html', context)


def remove_emp(request, emp_id=0):
    if emp_id:
        try:
            emp = Employee.objects.get(id=emp_id)
            emp.delete()
            return redirect('all_emp')
        except Employee.DoesNotExist:
            return HttpResponse("Invalid Employee ID")

    emps = Employee.objects.all()
    context = {
        'emps': emps
    }
    return render(request, 'remove_emp.html', context)


def filter_emp(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        dept = request.POST.get('dept')
        role = request.POST.get('role')

        emps = Employee.objects.all()

        if name:
            emps = emps.filter(
                Q(first_name__icontains=name) |
                Q(last_name__icontains=name)
            )

        if dept:
            emps = emps.filter(dept__name__icontains=dept)

        if role:
            emps = emps.filter(role__name__icontains=role)

        context = {
            'emps': emps
        }
        return render(request, 'all_emp.html', context)

    else:
        return render(request, 'filter_emp.html')
