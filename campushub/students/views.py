from django.shortcuts import render,redirect
from django.contrib import messages
from students.models import *
from django.contrib import admin
from django.urls import path
from students.views import *
from courses.models import course
from assignments.models import assignment
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.


@login_required(login_url="/login/")
def home_page(request):
    return render(request,'index.html')

def register(request):
    if request.method=='POST':
        data=request.POST
        username=data.get('username')
        firstname=data.get('first_name')
        lastname=data.get('last_name')
        email=data.get('email')
        password=data.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request,'USERNAME ALREADY EXIST')
            return redirect('/register/')

        user=User.objects.create(
            username=username,
            first_name=firstname,
            last_name=lastname,
            email=email,
        )
        user.set_password(password)
        user.save()

        return redirect("/login/")
    

    return render(request,'register.html')

def login_view(request):
    queryset=student_profile.objects.all()
    if request.method=='POST':
        data=request.POST
        username=data.get('username')
        password=data.get('password')

        if not User.objects.filter(username=username):
            messages.error(request,"USERNAME IS'NT EXIST TRY AGAIN!")
            return redirect('/login/')

        user=authenticate(request,username=username,password=password)
        
        if user is not None:
            login(request,user)
            return redirect('/dashboard/')
        else:
            messages.error(request,"invalid password")
    context={
        'student_profile':queryset
    }

    return render(request,'login.html',context)

def logout_view(request):
    logout(request)
    return redirect('/login/')

@login_required(login_url="/login/")
def dashboard(request):
    profile=student_profile.objects.get(user=request.user)
    courses=course.objects.count()
    assignments=assignment.objects.count()
    details=assignment.objects.all()
    pending=assignment.objects.filter(status='pending').count()
    completed=assignment.objects.filter(status='completed').count()


    context={
        'pic':profile,
        'courses':courses,
        'assignments':assignments,
        'complete':completed,
        'pending':pending,
        'detail':details,
    }
    return render(request,'dashboard.html',context)