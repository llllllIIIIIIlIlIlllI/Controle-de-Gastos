from datetime import date
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Categoria, Perfil, Transacao


class ModelTest(TestCase):
    """Valida os models, relacionamentos e representações textuais."""

    def setUp(self):
        self.usuario = User.objects.create_user(
            username="teste",
            password="senha-forte-123",
        )

    def test_perfil_e_categoria_sao_relacionados_ao_usuario(self):
        perfil = Perfil.objects.create(usuario=self.usuario)
        categoria = Categoria.objects.create(
            ds_categoria="Alimentação",
            usuario=self.usuario,
        )

        self.assertEqual(str(perfil), "teste")
        self.assertEqual(str(categoria), "Alimentação")
        self.assertEqual(categoria.usuario, self.usuario)

    def test_transacao_usa_categoria_e_tem_representacao_legivel(self):
        categoria = Categoria.objects.create(
            ds_categoria="Moradia",
            usuario=self.usuario,
        )
        transacao = Transacao.objects.create(
            descricao="Aluguel",
            valor=Decimal("1200.00"),
            tipo="despesa",
            data=date(2026, 12, 14),
            categoria=categoria,
            usuario=self.usuario,
        )

        self.assertEqual(str(transacao), "Aluguel")
        self.assertEqual(transacao.categoria, categoria)
        self.assertEqual(transacao.usuario, self.usuario)


class ViewTest(TestCase):
    """Valida autenticação, propriedade dos dados e fluxos principais."""

    def setUp(self):
        self.usuario = User.objects.create_user(
            username="usuario",
            password="senha-forte-123",
        )
        self.outro_usuario = User.objects.create_user(
            username="outro",
            password="senha-forte-123",
        )
        self.categoria = Categoria.objects.create(
            ds_categoria="Lazer",
            usuario=self.usuario,
        )
        self.transacao = Transacao.objects.create(
            descricao="Cinema",
            valor=Decimal("50.00"),
            tipo="despesa",
            data=date(2026, 12, 14),
            categoria=self.categoria,
            usuario=self.usuario,
        )
        self.client.force_login(self.usuario)

    def test_listagem_mostra_apenas_dados_do_usuario(self):
        outra_categoria = Categoria.objects.create(
            ds_categoria="Outros",
            usuario=self.outro_usuario,
        )
        Transacao.objects.create(
            descricao="Privada",
            valor=Decimal("20.00"),
            tipo="despesa",
            data=date(2026, 12, 14),
            categoria=outra_categoria,
            usuario=self.outro_usuario,
        )

        resposta = self.client.get(reverse("transacoes"))

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Cinema")
        self.assertNotContains(resposta, "Privada")

    def test_adicao_rejeita_valor_negativo_sem_erro_500(self):
        resposta = self.client.post(
            reverse("transacao_adicionar"),
            {
                "descricao": "Teste",
                "valor": "-10.00",
                "tipo": "despesa",
                "categoria": self.categoria.pk,
                "data": "2026-12-14",
            },
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "maior que zero")
        self.assertFalse(Transacao.objects.filter(descricao="Teste").exists())

    def test_edicao_nao_acessa_transacao_de_outro_usuario(self):
        outra_categoria = Categoria.objects.create(
            ds_categoria="Outro",
            usuario=self.outro_usuario,
        )
        transacao_outro = Transacao.objects.create(
            descricao="Outra",
            valor=Decimal("15.00"),
            tipo="receita",
            data=date(2026, 12, 14),
            categoria=outra_categoria,
            usuario=self.outro_usuario,
        )

        resposta = self.client.get(
            reverse("transacao_editar", args=[transacao_outro.pk])
        )

        self.assertEqual(resposta.status_code, 404)

    def test_exclusao_por_post_remove_transacao_do_usuario(self):
        resposta = self.client.post(
            reverse("transacao_remover", args=[self.transacao.pk])
        )

        self.assertRedirects(resposta, reverse("transacoes"))
        self.assertFalse(
            Transacao.objects.filter(pk=self.transacao.pk).exists()
        )

    def test_exclusao_get_nao_remove_transacao(self):
        resposta = self.client.get(
            reverse("transacao_remover", args=[self.transacao.pk])
        )

        self.assertRedirects(resposta, reverse("transacoes"))
        self.assertTrue(
            Transacao.objects.filter(pk=self.transacao.pk).exists()
        )

    def test_categoria_protegida_nao_e_removida(self):
        resposta = self.client.post(
            reverse("categoria_remover", args=[self.categoria.pk])
        )

        self.assertRedirects(resposta, reverse("categorias"))
        self.assertTrue(Categoria.objects.filter(pk=self.categoria.pk).exists())

    def test_formulario_de_exclusao_inclui_csrf(self):
        resposta = self.client.get(reverse("transacoes"))

        self.assertContains(resposta, "csrfmiddlewaretoken")
