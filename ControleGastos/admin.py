from django.contrib import admin
from .models import Receita, Despesa, Perfil
# Register your models here.

admin.site.register(Perfil)
admin.site.register(Despesa)
admin.site.register(Receita)