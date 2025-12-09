from django.test import TestCase
from django.urls import reverse
from django.db import IntegrityError

from .models import Livro, Usuario, Emprestimo


class ModelosTests(TestCase):
    def test_str_livro(self):
        livro = Livro.objects.create(titulo="Django do Zero", autor="Autor X", ano=2025)
        self.assertEqual(str(livro), "Django do Zero")

    def test_str_usuario(self):
        usuario = Usuario.objects.create(nome="Ana", email="ana@example.com")
        self.assertEqual(str(usuario), "Ana")

    def test_str_emprestimo(self):
        livro = Livro.objects.create(titulo="Livro A", autor="Autor", ano=2024)
        usuario = Usuario.objects.create(nome="Beto", email="beto@example.com")
        e = Emprestimo.objects.create(livro=livro, usuario=usuario)
        self.assertIn("Livro A", str(e))
        self.assertIn("Beto", str(e))

    def test_email_unico(self):
        Usuario.objects.create(nome="Cris", email="cris@example.com")
        with self.assertRaises(IntegrityError):
            Usuario.objects.create(nome="Cris 2", email="cris@example.com")


class ViewsTests(TestCase):
    def setUp(self):
        self.livro = Livro.objects.create(titulo="Livro Teste", autor="Autor", ano=2023)
        self.usuario = Usuario.objects.create(nome="Duda", email="duda@example.com")
        self.emprestimo = Emprestimo.objects.create(livro=self.livro, usuario=self.usuario)

    def test_home_status(self):
        resp = self.client.get(reverse("home"))
        self.assertEqual(resp.status_code, 200)

    def test_livros_view_lista(self):
        resp = self.client.get(reverse("livros"))
        self.assertEqual(resp.status_code, 200)
        self.assertIn(self.livro, resp.context["livros"])

    def test_usuarios_view_lista(self):
        resp = self.client.get(reverse("usuarios"))
        self.assertEqual(resp.status_code, 200)
        self.assertIn(self.usuario, resp.context["usuarios"])

    def test_emprestimos_view_lista(self):
        resp = self.client.get(reverse("emprestimos"))
        self.assertEqual(resp.status_code, 200)
        self.assertIn(self.emprestimo, resp.context["emprestimos"])
