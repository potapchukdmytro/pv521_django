from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.views.decorators.http import require_POST
from .forms import RegisterForm

# Create your views here.
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('account:login')
    else:
        form = RegisterForm()

    context = { 'form': form }

    return render(request, 'account/register.html', context)

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            return redirect('home:index')
    else:
        form = AuthenticationForm()

    context = { 'form': form }

    return render(request, 'account/login.html', context)

@require_POST
def logout_view(request):
    logout(request)
    return redirect('home:index')

def profile_view(request):
    return render(request, 'account/profile.html')