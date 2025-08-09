from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from .models import Login
from .forms import LoginForm,RegisterForm
from django.contrib.auth.models import User
from django.contrib import messages


# Create your views here.

def log_in(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('homepage')
            else:
                form.add_error(None, "Invalid username or password")
    else:
        form = LoginForm()

    return render(request, 'log_in.html', {'form': form})




def sign_up(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)  
            user.set_password(form.cleaned_data['password'])  # <-- This is correct
            user.save() 
            messages.success(request, 'Account created successfully!')
            return redirect('log_in') 
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = RegisterForm()
    return render(request, 'signup.html', {'form': form})


def log_out(request):

    logout(request)

    return redirect('log_in')