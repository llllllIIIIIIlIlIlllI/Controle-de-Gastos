from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from django.views.generic import RedirectView
from ControleGastos import views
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
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(pattern_name='home')),
    path('home/', views.view_home, name='home'),
    path('cadastro/', views.view_cadastrar_usuario, name='cadastro'),
    path('login/', auth_views.LoginView.as_view(template_name="login.html"), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('transacoes/', views.view_exibir_transacoes, name= 'transacoes'),
    path('categorias/', views.view_exibir_categorias, name= 'categorias'),
    path('categorias/remover/<int:id_categoria>', views.view_categorias_remover, name='categorias/remover'),
    path('transacoes/remover/<int:id_transacao>', views.view_transacoes_remover, name='transacoes/remover'),
    path('categorias/adicionar/', views.view_categorias_adicionar, name= 'categorias/adicionar'),
    path('transacoes/adicionar/', views.view_transacoes_adicionar, name='transacoes/adicionar'),
    path('transacoes/editar/<int:id_transacao>', views.view_transacoes_editar, name='transacoes/editar'),
    path('categorias/editar/<int:id_categoria>', views.view_categorias_editar, name='categorias/editar'),

]
