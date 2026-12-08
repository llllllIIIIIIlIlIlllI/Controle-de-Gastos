from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Receita(models.Model):
    id_receita = models.AutoField(primary_key= True , unique= True, verbose_name= "Id da receita")
    valor = models.DecimalField(verbose_name= "Valor", max_digits= 12, decimal_places= 2)
    ds_receita = models.CharField(verbose_name= "Descrição", max_length= 100)
    data = models.DateTimeField(auto_now_add= True, verbose_name= "Horário da Transação")

    def __str__(self):
        return self.ds_receita

class Despesa(models.Model):
    id_despesa = models.AutoField(primary_key= True , unique= True, verbose_name= "Id da receita")
    valor = models.DecimalField(verbose_name= "Valor", max_digits= 12, decimal_places= 2)
    ds_despesa = models.CharField(verbose_name= "Descrição", max_length= 100)
    data = models.DateTimeField(auto_now_add= True, verbose_name= "Horário da Transação")

    def __str__(self):
        return self.ds_despesa

class Perfil(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    saldo = models.DecimalField(max_digits = 12, decimal_places= 2, default= 0.00)

    def __str__(self):
        return self.usuario.username