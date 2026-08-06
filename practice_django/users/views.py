from django.shortcuts import render, redirect
from users.forms import RegisterForm, LoginForm
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy

def register(request):
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your registration done")
            return redirect('register')
    return render(request, 'registration/register.html', {'form':form})

def login_user(request):
    form = LoginForm()
    if request.method == "POST":
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Your login done")
            return redirect('login-user')
    return render(request, 'registration/login.html', {"form":form})

class CustomLogin(LoginView):
    form_class = LoginForm

    def get_success_url(self):
        next_url = self.request.GET.get('next')
        return next_url if next_url else super().get_success_url()
        
def logout_user(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login-user')

    

