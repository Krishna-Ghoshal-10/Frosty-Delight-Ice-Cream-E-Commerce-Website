from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import logout,login
from django.contrib import messages


# password for test user is Krishna$$$***000
# Create your views here.
def index(request):
    if request.user.is_anonymous:
        return redirect("/login")
    return render(request, 'index.html')

def loginUser(request):
    if request.method=="POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        #check if user has entered correct credentials
        user = authenticate(username="username", password="password")
        if user is not None:
          # A backend authenticated the credentials
          login(request, user)
          return redirect("/")
        else:
            # No backend authenticated the credentials
            return render(request, 'login.html')
        
    return render(request, 'login.html')
def base_view(request):
    messages.success(request,"Logged in successfully")
    return('index')

def logoutUser(request):
    logout(request)
    return redirect("/login")