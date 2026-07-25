from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Patient, Report, Doctor

def base(request):
    return render(request, 'base.html')

def index(request):
    return render(request, 'index.html')

def signup(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        e = request.POST.get('email')
        p = request.POST.get('password')
        cp = request.POST.get('confirm_password')
        if p != cp:
            messages.error(request, 'Passwords do not match')
        elif User.objects.filter(username=u).exists():
            messages.error(request, 'Username already taken')
        else:
            user = User.objects.create_user(username=u, email=e, password=p)
            auth_login(request, user)
            return redirect('dashboard')
    return render(request, 'signup.html')

def login_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user is not None:
            auth_login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'login.html')


@login_required(login_url='login')
def dashboard(request):
    patients = Patient.objects.all()
    return render(request, 'dashboard.html', {'patients': patients})

def logout_user(request):
    auth_logout(request)
    return redirect('index')

@login_required(login_url='login')
def add_patient(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        symptoms = request.POST.get('symptoms')
        doctor_id = request.POST.get('doctor')
        
        doctor = None
        if doctor_id:
            doctor = Doctor.objects.get(id=doctor_id)
            
        Patient.objects.create(name=name, age=age, gender=gender, phone=phone, address=address, symptoms=symptoms, doctor=doctor)
        messages.success(request, 'Patient added successfully')
        return redirect('dashboard')
    
    doctors = Doctor.objects.all()
    return render(request, 'add_patient.html', {'doctors': doctors})

@login_required(login_url='login')
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patient_list.html', {'patients': patients})

@login_required(login_url='login')
def add_report(request):
    if request.method == 'POST':
        patient_id = request.POST.get('patient')
        report_type = request.POST.get('report_type')
        report_file = request.FILES.get('report_file')
        doctor_id = request.POST.get('doctor')
        
        if patient_id:
            patient = Patient.objects.get(id=patient_id)
            doctor = None
            if doctor_id:
                doctor = Doctor.objects.get(id=doctor_id)
            Report.objects.create(patient=patient, report_type=report_type, report_file=report_file, doctor=doctor)
            messages.success(request, 'Report added successfully')
            return redirect('dashboard')
            
    patients = Patient.objects.all()
    doctors = Doctor.objects.all()
    return render(request, 'add_report.html', {'patients': patients, 'doctors': doctors})

@login_required(login_url='login')
def add_doctor(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        specialization = request.POST.get('specialization')
        phone = request.POST.get('phone')
        Doctor.objects.create(name=name, specialization=specialization, phone=phone)
        messages.success(request, 'Doctor added successfully')
        return redirect('dashboard')
    return render(request, 'add_doctor.html')

@login_required(login_url='login')
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctor_list.html', {'doctors': doctors})

@login_required(login_url='login')
def report_list(request):
    reports = Report.objects.all()
    return render(request, 'report_list.html', {'reports': reports})

@login_required(login_url='login')
def view_report(request, report_id):
    report = Report.objects.get(id=report_id)
    return render(request, 'view_report.html', {'report': report})