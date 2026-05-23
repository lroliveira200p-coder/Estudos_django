from django.shortcuts import get_object_or_404, redirect, render
from .models import Topic, Entrada
from .forms import TopicForm, EntradaForm
from django.http import HttpResponse

def index(request):
    return render(request, 'alunos/index.html')

def topics(request):
    topics_list = Topic.objects.order_by('date_added')
    context = {'topics': topics_list}
    return render(request, 'alunos/topics.html', context)

def topic(request, topic_id):
    topic = Topic.objects.get(id=topic_id)
    entradas = topic.entrada_set.order_by('-date_added')
    context = {'topic': topic, 'entradas': entradas}
    return render(request, 'alunos/topic.html', context)

def new_topic(request):
    """Adiciona um novo topico"""
    if request.method != 'POST':
        # cria um formulario vazio/branco
        form = TopicForm()
    else:
        # fomulario preenchido com dados
        form = TopicForm(request.POST)
        # se o formulario for valido ele salva o topico no SGBD
        if form.is_valid():
            form.save()
            return redirect('topics')
    context = {'form': form}
    return render(request, 'alunos/new_topic.html', context)


def new_entry(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    if request.method != 'POST':
        form = EntradaForm()
    else:
        form = EntradaForm(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return redirect('topic', topic_id=topic_id)
    context = {'topic': topic, 'form': form}
    return render(request, 'alunos/new_entry.html', context)

def edit_entry(request, entry_id):
    entry = get_object_or_404(Entrada, id=entry_id)
    topic = entry.topic

    if request.method != "POST":
        form = EntradaForm(instance=entry)
    else:
        form = EntradaForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('topic', topic_id=topic.id)

    context = {'entry': entry, 'topic': topic, 'form': form}
    return render(request, 'alunos/edit_entry.html', context)