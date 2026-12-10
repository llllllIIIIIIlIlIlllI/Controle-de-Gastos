from django.contrib import admin
from .models import Categoria, Perfil, Transacao

admin.site.register(Perfil)
admin.site.register(Categoria)
admin.site.register(Transacao)