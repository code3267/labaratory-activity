from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

def member_login(request):
    if request.user.is_authenticated:
        return redirect(settings.LOGIN_REDIRECT_URL)

    error_message = None

    if request.method == 'POST':
        username_input = request.POST.get('username')
        password_input = request.POST.get('password')

        user = authenticate(request, username=username_input, password=password_input)

        if user is not None:
            login(request, user)
            next_url = request.GET.get('next')
            return redirect(next_url or settings.LOGIN_REDIRECT_URL)
        else:
            error_message = "Invalid username or password. Please try again."

    return render(request, 'lounge/login.html', {'error_message': error_message})


@login_required
def lounge_dashboard(request):
    return render(request, 'lounge/dashboard.html')


def member_logout(request):
    logout(request)
    return render(request, 'lounge/logged_out.html')