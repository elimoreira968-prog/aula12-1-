# python
# FILE: booknest/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("livros/", views.livros, name="livros"),
    path("usuarios/", views.usuarios, name="usuarios"),
    path("emprestimos/", views.emprestimos, name="emprestimos"),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]