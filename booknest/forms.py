from django import forms
from .models import Livro, Usuario, Emprestimo

class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = '__all__'

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = '__all__'

class EmprestimoForm(forms.ModelForm):
    class Meta:
        model = Emprestimo
        fields = '__all__'
