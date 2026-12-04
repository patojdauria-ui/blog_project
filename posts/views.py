from django.shortcuts import render


def inicio(request):
    return render(request, 'posts/inicio.html')


def acerca(request):
    return render(request, 'posts/acerca.html')

from django.shortcuts import render
from .models import Post


def lista_posts(request):
    posts = Post._default_manager.filter(estado="publicado").order_by("-fecha_creacion")
    context = {"posts": posts}
    return render(request, "posts/lista_posts.html", context)