from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm
from django.views.decorators.csrf import ensure_csrf_cookie


# REGISTER
def register(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('user_login')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


# LOGIN


@ensure_csrf_cookie
def user_login(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        pass1 = request.POST.get('pass1')

        user = authenticate(
            request,
            username=username,
            password=pass1
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        messages.error(request, 'Invalid username or password')

    return render(request, 'accounts/login.html')
# LOGOUT
def user_logout(request):

    if request.method == 'POST':
        logout(request)
        return redirect('user_login')

    return redirect('dashboard')


# DASHBOARD
@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')


