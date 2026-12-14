from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import ProtectedError
from django.http import HttpRequest
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CadastroForm, CategoriaForm, TransacaoForm
from .models import Categoria, Perfil, Transacao


def view_cadastrar_usuario(request: HttpRequest):
    """Cadastra um usuário, cria seu perfil e inicia a sessão."""
    if request.method == "POST":
        form = CadastroForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            Perfil.objects.create(usuario=usuario)
            login(request, usuario)
            messages.success(request, "Conta criada com sucesso!")
            return redirect("home")
    else:
        form = CadastroForm()

    return render(request, "cadastro.html", {"form": form})


@login_required
def view_home(request: HttpRequest):
    """Exibe o resumo financeiro do usuário autenticado."""
    transacoes = (
        Transacao.objects.filter(usuario=request.user)
        .select_related("categoria")
    )

    total_receitas = 0
    total_despesas = 0
    gastos_por_categoria = {}

    for transacao in transacoes:
        if transacao.tipo == "receita":
            total_receitas += transacao.valor
        else:
            total_despesas += transacao.valor
            nome_categoria = transacao.categoria.ds_categoria
            gastos_por_categoria[nome_categoria] = (
                gastos_por_categoria.get(nome_categoria, 0)
                + transacao.valor
            )

    contexto = {
        "saldo": total_receitas - total_despesas,
        "total_receitas": total_receitas,
        "total_despesas": total_despesas,
        "ultimas": transacoes[:5],
        "labels": list(gastos_por_categoria.keys()),
        "valores": [float(valor) for valor in gastos_por_categoria.values()],
    }
    return render(request, "base.html", contexto)


@login_required
def view_exibir_transacoes(request: HttpRequest):
    """Lista as transações do usuário, com filtro opcional por descrição."""
    pesquisa = request.GET.get("search", "").strip()
    transacoes = (
        Transacao.objects.filter(usuario=request.user)
        .select_related("categoria")
    )

    if pesquisa:
        transacoes = transacoes.filter(descricao__icontains=pesquisa)

    return render(request, "transacoes.html", {"transacoes": transacoes})


@login_required
def view_transacoes_adicionar(request: HttpRequest):
    """Cria uma transação vinculada ao usuário autenticado."""
    if request.method == "POST":
        form = TransacaoForm(request.POST, user=request.user)
        if form.is_valid():
            transacao = form.save(commit=False)
            transacao.usuario = request.user
            transacao.save()
            messages.success(request, "Transação adicionada com sucesso!")
            return redirect("transacoes")
    else:
        form = TransacaoForm(user=request.user)

    contexto = {"form": form, "titulo": "Nova transação"}
    return render(request, "transacao_add.html", contexto)


@login_required
def view_transacoes_editar(request: HttpRequest, id_transacao):
    """Edita uma transação pertencente ao usuário autenticado."""
    transacao = get_object_or_404(
        Transacao,
        id_transacao=id_transacao,
        usuario=request.user,
    )

    if request.method == "POST":
        form = TransacaoForm(
            request.POST,
            instance=transacao,
            user=request.user,
        )
        if form.is_valid():
            transacao = form.save(commit=False)
            transacao.usuario = request.user
            transacao.save()
            messages.success(request, "Transação atualizada com sucesso!")
            return redirect("transacoes")
    else:
        form = TransacaoForm(instance=transacao, user=request.user)

    contexto = {"form": form, "titulo": "Editar transação"}
    return render(request, "transacao_editar.html", contexto)


@login_required
def view_transacoes_remover(request: HttpRequest, id_transacao):
    """Remove uma transação por POST, respeitando a propriedade do usuário."""
    transacao = get_object_or_404(
        Transacao,
        id_transacao=id_transacao,
        usuario=request.user,
    )

    if request.method == "POST":
        transacao.delete()
        messages.success(request, "Transação removida com sucesso!")
        return redirect("transacoes")

    return redirect("transacoes")


@login_required
def view_exibir_categorias(request: HttpRequest):
    """Lista as categorias do usuário, com filtro opcional por nome."""
    pesquisa = request.GET.get("search", "").strip()
    categorias = Categoria.objects.filter(usuario=request.user)

    if pesquisa:
        categorias = categorias.filter(ds_categoria__icontains=pesquisa)

    return render(request, "categorias.html", {"categorias": categorias})


@login_required
def view_categorias_adicionar(request: HttpRequest):
    """Cria uma categoria vinculada ao usuário autenticado."""
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            categoria = form.save(commit=False)
            categoria.usuario = request.user
            categoria.save()
            messages.success(request, "Categoria adicionada com sucesso!")
            return redirect("categorias")
    else:
        form = CategoriaForm()

    contexto = {"form": form, "titulo": "Nova categoria"}
    return render(request, "categoria_add.html", contexto)


@login_required
def view_categorias_editar(request: HttpRequest, id_categoria):
    """Edita uma categoria pertencente ao usuário autenticado."""
    categoria = get_object_or_404(
        Categoria,
        id_categoria=id_categoria,
        usuario=request.user,
    )

    if request.method == "POST":
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            categoria = form.save(commit=False)
            categoria.usuario = request.user
            categoria.save()
            messages.success(request, "Categoria atualizada com sucesso!")
            return redirect("categorias")
    else:
        form = CategoriaForm(instance=categoria)

    contexto = {"form": form, "titulo": "Editar categoria"}
    return render(request, "categoria_editar.html", contexto)


@login_required
def view_categorias_remover(request: HttpRequest, id_categoria):
    """Remove uma categoria por POST, impedindo perda de transações."""
    categoria = get_object_or_404(Categoria, id_categoria=id_categoria, usuario=request.user)

    if request.method == "POST":
        try:
            categoria.delete()
        except ProtectedError:
            messages.error(
                request,
                "Não é possível remover uma categoria com transações.",
            )
        else:
            messages.success(request, "Categoria removida com sucesso!")

    return redirect("categorias")
