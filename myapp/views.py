from os import name
from django.shortcuts import render, redirect, HttpResponse
from .models import Department, Employee

# Create your views here.
def home(request):
    empList = Employee.objects.all()
    return render(request, 'home.html', { 'empList' : empList })

def create(request):
    
    deptList = Department.objects.all()
    if request.method == "GET": 
        
        return render(request, 'create.html', { 'deptList' : deptList })
    else:
        
        if request.POST.get("action") == "Register":
        
            success=None
                        
            #Insert the data into the database table : By using model class object
            #if request.method == "POST":
        
            #validations
            try:
                EmpId = request.POST.get('EmpId')
                if not EmpId:
                    raise ValueError("Employee ID cannot be empty.")
                if not EmpId.isdigit():
                    raise ValueError("Employee ID must be numeric.")
                    #return render(request, 'valueerror.html', { 'error' : error })
            except ValueError as a:
                error1 = str(a)

            try:
                Ename = request.POST.get('Ename')
                if not Ename:
                    raise ValueError("Name cannot be empty.")
                if name.isdigit():
                    raise ValueError("Name cannot be numeric.")
                    #return render(request, 'valueerror.html', { 'error' : error })
            except ValueError as b:
                error2 = str(b)

            try:
                Password = request.POST.get('Password')
                if not Password:
                    raise ValueError("Password cannot be empty.")
                if len(Password) < 6:
                    raise ValueError("Password must be at least 6 characters long.")
                    #return render(request, 'valueerror.html', { 'error' : error })
            except ValueError as c:
                error3 = str(c)

            try:
                Gender = request.POST.get('Gender')
                if not Gender:
                    raise ValueError("Gender cannot be empty.")
                if Gender not in ['Male', 'Female']:
                    raise ValueError("Gender must be either 'Male' or 'Female'.")
                    #return render(request, 'valueerror.html', { 'error' : error })
            except ValueError as d:
                error4 = str(d)

            try:
                Dob = request.POST.get('Dob')
                if not Dob:
                    raise ValueError("Date of Birth cannot be empty.")
                #Additional date format validation can be added here
                    #return render(request, 'valueerror.html', { 'error' : error })
            except ValueError as e:
                error5 = str(e)

            try:
                Phone = request.POST.get('Phone')
                if not Phone:
                    raise ValueError("Phone number cannot be empty.")
                if not Phone.isdigit() or len(Phone) != 10:
                    raise ValueError("Phone number must be a 10-digit numeric value.")
                    #return render(request, 'valueerror.html', { 'error' : error })
            except ValueError as f:
                error6 = str(f)

            try:
                Email = request.POST.get('Email')
                if not Email:
                    raise ValueError("Email cannot be empty.")
                if '@' not in Email or '.' not in Email:
                    raise ValueError("Invalid email format.")
                    #return render(request, 'valueerror.html', { 'error' : error })
            except ValueError as g:
                error7 = str(g)

            try:
                Salary = request.POST.get('Salary')
                if not Salary:
                    raise ValueError("Salary cannot be empty.")
                if not Salary.isdigit():
                    raise ValueError("Salary must be a numeric value.")
                    #return render(request, 'valueerror.html', { 'error' : error })
            except ValueError as h:
                error8 = str(h)    

            try:
                Address = request.POST.get('Address')
                if not Address:
                    raise ValueError("Address cannot be empty.")
                if len(Address) < 10:
                    raise ValueError("Address must be at least 10 characters long.")
                #return render(request, 'valueerror.html', { 'error' : error })
            except ValueError as i:
                error9 = str(i)

            try:
                DeptNo = request.POST.get('DeptNo')
                if not DeptNo:
                    raise ValueError("Department cannot be empty.")
                #return render(request, 'valueerror.html', { 'error' : error })
            except ValueError as j:
                error10 = str(j)



    #If all validations are passed, then insert the data
    dept = Department.objects.get(DeptNo = (request.POST.get('DeptNo')))            
    Employee.objects.create(
    EmpId = EmpId,
    Ename = Ename,
    Password = Password,
    Gender = Gender,
    Dob = Dob,
    Phone = Phone,
    Email = Email,
    Salary = Salary,
    Address = Address,
    DeptNo = dept
    )
    success = "Employee Registered Successfully."
    return render(request, 'create.html', { 'deptList' : deptList },{ 'success' : success })
             
  

def edit(request, EmpId):
    return render(request, 'edit.html')

def delete(request, EmpId):
   return render(request, 'delete.html')

def pagenotfound(request):
    return render(request, 'pagenotfound.html')

