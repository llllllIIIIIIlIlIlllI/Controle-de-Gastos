from django.contrib import admin
from django.urls import path
from ControleGastos import views
from django.contrib.auth import views as auth_views
"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

urlpatterns = [
    path('', views.view_teste),
    path('admin/', admin.site.urls),
    path('home/', views.view_teste, name= 'Teste'),
    path('cadastro/', views.view_cadastrar_usuario, name= 'cadastro'),
    path('login/', auth_views.LoginView.as_view(template_name="login.html"), name= 'login'),
    path('accounts/profile/', views.view_teste, name= 'profile')
]
