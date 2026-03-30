from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from .models import Categoria
from .forms import CategoriaForm

# Create your views here.
def criar_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categoria:home_categoria')
    
    else:
        form = CategoriaForm()

    return render(request, 'categoria/form_categoria.html', {'form': form})

def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        
        if form.is_valid():
            form.save()
            return redirect('categoria:editar_categoria', id=categoria.id)
    else:
        form = CategoriaForm(instance=categoria)

    return render(request, 'categoria/form_categoria.html', {'form': form, 'categoria': categoria})

def deletar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == 'POST':
        if request.POST.get('acao') == 'deletar':
            categoria.delete()
        return redirect('categoria:home_categoria')
    return render(request, 'categoria/deletar_categoria.html', {'categoria': categoria})

def listar_categoria(request):
    categorias = Categoria.objects.all().order_by('id')
    return render(request, 'categoria/listar_categoria.html', {'categorias': categorias})

def detalhar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    return render(request, 'categoria/detalhar_categoria.html', {'categoria': categoria})

def home_categoria(request):
    ultimas_categorias = Categoria.objects.order_by('-id')[:10]
    return render(
        request,
        'categoria/home_categoria.html',
        {'ultimas_categorias': ultimas_categorias},
    )