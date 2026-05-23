from django import forms
from .models import Topic, Entrada

class TopicForm(forms.ModelForm):
    """Formulario para criar um novo topico"""
    class Meta:
        model = Topic
        fields = ['text']
        labels = {'text': 'Digite o nome de um topico: '}

class EntradaForm(forms.ModelForm):
    """Formulario para adicionar anotações aos topicos"""
    class Meta:
        model = Entrada
        fields = ['text']
        labels = {'text': 'Digite algo sobre o tema: '}
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}
