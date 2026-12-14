from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import ProtectedError
from django.http import HttpRequest
from django.shortcuts import render, redirect, get_object_or_404

from .forms import CadastroForm, CategoriaForm, TransacaoForm
from .models import Categoria, Perfil, Transacao


def view_cadastrar_usuario(request):
    if request.method == "POST":
        form = CadastroForm(request.POST)

        if form.is_valid():
            usuario = form.save()
            Perfil.objects.create(usuario=usuario)
            login(request, usuario)
            return redirect("home")
    else:
        form = CadastroForm()

    return render(request, 'cadastro.html', {"form": form})



@login_required
def view_home(request):
    transacoes = Transacao.objects.filter(usuario=request.user).select_related("categoria")

    total_receitas = 0
    total_despesas = 0
    gastos_por_categoria = {}

    for t in transacoes:
        if t.tipo == "receita":
            total_receitas += t.valor
        else:
            total_despesas += t.valor
            nome = t.categoria.ds_categoria
            gastos_por_categoria[nome] = gastos_por_categoria.get(nome, 0) + t.valor

    contexto = {
        "saldo": total_receitas - total_despesas,
        "total_receitas": total_receitas,
        "total_despesas": total_despesas,
        "ultimas": transacoes[:5],
        "labels": list(gastos_por_categoria.keys()),
        "valores": [float(v) for v in gastos_por_categoria.values()],
    }
    return render(request, 'base.html', contexto)


@login_required
def view_exibir_transacoes(request):
    pesquisa = request.GET.get("search", "")

    transacoes = Transacao.objects.filter(usuario=request.user)

    if pesquisa:
        transacoes = transacoes.filter(descricao__icontains = pesquisa)

    return render (request, 'transacoes.html', {'transacoes': transacoes})

@login_required
def view_transacoes_adicionar(request: HttpRequest):
    if request.method == "POST":
        form = TransacaoForm(request.POST, user=request.user)
        if form.is_valid():
            transacao = form.save(commit=False)
            transacao.usuario = request.user
            transacao.save()
            return redirect("transacoes")
    else:
        form = TransacaoForm(user=request.user)

    contexto = {
        "form": form,
        "titulo": "Nova transação",
    }
    return render(request, 'transacao_add.html', contexto)


@login_required
def view_transacoes_editar(request: HttpRequest, id_transacao):
    transacao = get_object_or_404(Transacao, id_transacao=id_transacao, usuario=request.user)

    if request.method == "POST":
        form = TransacaoForm(request.POST, instance=transacao)
        if form.is_valid():
            transcao = form.save(commit=False)
            transcao.usuario = request.user
            transacao.save()
            return redirect("transacoes")
    else:
        form = TransacaoForm(instance=transacao)

    contexto = {
        "form": form,
        "titulo": "Editar transação",
    }
    return render(request, 'transacao_editar.html', contexto)


@login_required
def view_transacoes_remover(request: HttpRequest, id_transacao):
    transacao = get_object_or_404(Transacao, id_transacao = id_transacao)
    transacao.delete()

    return redirect ("transacoes")

@login_required
def view_exibir_categorias(request):
    pesquisa = request.GET.get("search", "")

    categorias = Categoria.objects.filter(usuario=request.user)

    if pesquisa:
        categorias = categorias.filter(ds_categoria__icontains = pesquisa)

    return render (request, 'categorias.html', {'categorias': categorias})



@login_required
def view_categorias_adicionar(request: HttpRequest):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            categoria = form.save(commit=False)
            categoria.usuario = request.user
            categoria.save()
            return redirect("transacoes")
    else:
        form = CategoriaForm()

    contexto = {
        "form": form,
        "titulo": "Nova categoria",
    }
    return render(request, 'categoria_add.html', contexto)

@login_required
def view_categorias_remover(request: HttpRequest, id_categoria):
    categoria = get_object_or_404(Categoria, id_categoria=id_categoria)
    categoria.delete()

    return redirect('categorias')

@login_required
def view_categorias_editar(request: HttpRequest, id_categoria):
    categoria = get_object_or_404(Categoria, id_categoria=id_categoria, usuario=request.user)

    if request.method == "POST":
        form = TransacaoForm(request.POST, instance=categoria)
        if form.is_valid():
            categoria = form.save(commit=False)
            categoria.usuario = request.user
            categoria.save()
            return redirect("transacoes")
    else:
        form = TransacaoForm(instance=categoria)

    contexto = {
        "form": form,
        "titulo": "Editar categoria",
    }
    return render(request, 'categoria_editar.html', contexto)