from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.models import User


class CadastroForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username"]                    
        labels = {"username": "Nome de usuário",}
                                            
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].help_text = ""
        self.fields["password2"].help_text = ""