from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.http import HttpResponse, HttpRequest
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Perfil
from .forms import CadastroForm
# Create your views here.

def view_teste(request):
    return HttpResponse("Olá")

def view_cadastrar_usuario(request):
    if request.method == "POST":
        form = CadastroForm(request.POST)

        if form.is_valid():
            usuario = form.save()

            Perfil.objects.create(usuario = usuario)

            login(request, usuario)

            return redirect("home")

    else:
        form = CadastroForm

    contexto = {
        "form": form
    }

    return render(request, 'cadastro.html', contexto)