# python
# FILE: booknest/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    return render(request, 'booknest/index.html')

@login_required
def livros(request):
    return render(request, 'booknest/livros.html')

@login_required
def usuarios(request):
    return render(request, 'booknest/usuarios.html')

@login_required
def emprestimos(request):
    return render(request, 'booknest/emprestimos.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'booknest/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm(request)
    return render(request, 'booknest/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')