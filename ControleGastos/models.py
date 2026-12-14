from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


class Perfil(models.Model):
    """Armazena dados financeiros associados ao usuário."""

    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    saldo = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

    def __str__(self):
        return self.usuario.username


class Categoria(models.Model):
    """Representa uma categoria financeira do usuário."""

    id_categoria = models.AutoField(primary_key=True, unique=True, verbose_name="Id da categoria")
    ds_categoria = models.CharField(max_length=50, verbose_name="Categoria")
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.ds_categoria


class Transacao(models.Model):
    """Representa uma receita ou despesa vinculada a uma categoria."""

    TIPOS = [
        ("receita", "Receita"),
        ("despesa", "Despesa"),
    ]

    id_transacao = models.AutoField(primary_key=True, unique=True, verbose_name="Id da transação")
    descricao = models.CharField(max_length=100, verbose_name="Descrição")
    valor = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Valor")
    tipo = models.CharField(max_length=10, choices=TIPOS, default="despesa", verbose_name="Tipo")
    data = models.DateField(default=timezone.localdate, verbose_name="Data")
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        ordering = ["-data", "-id_transacao"]

    def __str__(self):
        return self.descricao
