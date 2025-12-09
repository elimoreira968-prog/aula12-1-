# python
# FILE: projeto_root/urls.py (substitua pelo caminho real do arquivo)
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('booknest.urls')),
]