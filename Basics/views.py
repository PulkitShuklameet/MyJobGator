from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .models import Signup, Login, contact

def home(request):
    print("Home view called ✅")
    return render(request, 'content.html')

def about(request):
    print("About view called ✅")
    return render(request, 'about.html')

def contact1(request):
    return render(request, 'contact.html')

def signup(request):
    return render(request, 'signup_admin.html')
# def signup_admin(request):
#     if request.method == 'POST':
#       username=request.POST.get('username')
#       name=request.POST.get('name')
#       email=request.POST.get('email')
#       user=authenticate(request, username=username)
#       if user is not None:
#           login(request, user)

#           if 
def signup_admin(request):
    return render(request, 'signup_admin.html')
def contact(request):
    if request.method == 'POST':
        yourname = request.POST.get('yourname')
        yourcontact = request.POST.get('yourcontact')
        email = request.POST.get('email')
        address = request.POST.get('address')
    return render(request, 'contact.html')

def signup_view(request):
    if request.method == 'POST':
        Signup.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            enrollmentno=request.POST.get('enrollmentno'),
            branchname=request.POST.get('branchname'),
            Course=request.POST.get('Course'),
            Courseyear=request.POST.get('Courseyear'),
            fathersname=request.POST.get('fathersname'),
            mothersname=request.POST.get('mothersname'),
            gender=request.POST.get('gender'),
            addresses=request.POST.get('addresses'),
            contact=request.POST.get('contact'),
            passwords=request.POST.get('passwords')
        )
        messages.success(request, 'Signup successful!')
    return render(request, 'signup.html')

def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        remember = request.POST.get("remember", "off")

        user = authenticate(request, username=email, password=password)  # Use email as username
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome {user.username}!")
            return redirect('home')
        else:
            messages.error(request, "Invalid credentials")

        # Save login entry in your Login model
        Login.objects.create(
            email=email,
            passwords=password,
            remember=remember
        )

    return render(request, "login.html")

def student_login(request):
    return render(request, 'student_login.html')

def admin_login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')  # Create this view later
        else:
            messages.error(request, 'Invalid credentials or not an admin.')
    
    return render(request, 'admin_login.html')
def admin_login(request):
    return render(request, 'admin_login.html')

def student_login(request):
    return render(request, 'student_login.html')
