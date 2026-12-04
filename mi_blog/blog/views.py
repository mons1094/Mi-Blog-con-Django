from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from .models import Post


def lista_posts(request):
  posts = Post.objects.all()
  return render(request, 'blog/lista_posts.html', {'posts': posts})

def detalle_post(request, pk):
  post = get_object_or_404(Post, pk=pk)
  return render(request, 'blog/post_detail.html', {'post': post})

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('lista_posts')
    else:
        form = UserCreationForm()
    return render(request, 'registration/registro.html', {'form': form})

@login_required
def crear_post(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        contenido = request.POST.get('contenido')
        imagen = request.FILES.get('imagen')
        if titulo and contenido:
            Post.objects.create(
                titulo=titulo,
                contenido=contenido,
                imagen=imagen,
                autor=request.user,
            )
            return redirect('lista_posts')
    return render(request, 'blog/crear_post.html')