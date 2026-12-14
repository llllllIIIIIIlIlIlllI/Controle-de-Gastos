from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

from .models import Categoria, Transacao


class CadastroForm(UserCreationForm):
    """Formulário de criação de usuário com nomes amigáveis."""

    class Meta:
        model = User
        fields = ["username"]
        labels = {"username": "Nome de usuário"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].help_text = ""
        self.fields["password2"].help_text = ""


class TransacaoForm(forms.ModelForm):
    """Valida os dados de uma receita ou despesa."""

    class Meta:
        model = Transacao
        fields = ["descricao", "valor", "tipo", "categoria", "data"]
        widgets = {
            "data": forms.DateInput(
                attrs={"type": "date"},
                format="%Y-%m-%d",
            ),
        }

    def clean_valor(self):
        """Garante que o valor da transação seja positivo."""
        valor = self.cleaned_data.get("valor")
        if valor is not None and valor <= 0:
            raise ValidationError("O valor precisa ser maior que zero.")
        return valor

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)
        if user is not None:
            self.fields["categoria"].queryset = Categoria.objects.filter(
                usuario=user
            )


class CategoriaForm(forms.ModelForm):
    """Valida os dados de uma categoria."""

    class Meta:
        model = Categoria
        fields = ["ds_categoria"]
