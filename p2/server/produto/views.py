from django.shortcuts import get_object_or_404, redirect, render
from .forms import ProdutoForm
from .models import Produto


def home_produto(request):
    ultimas_produtos = Produto.objects.order_by('-id')[:10]
    return render(
        request,
        'produto/home_produto.html',
        {'ultimas_produtos': ultimas_produtos},
    )


def criar_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('produto:home_produto')
    else:
        form = ProdutoForm()

    return render(request, 'produto/form_produto.html', {'form': form})


def editar_produto(request, id):
    produto = get_object_or_404(Produto, id=id)
    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)

        if form.is_valid():
            form.save()
            return redirect('produto:editar', id=produto.id)
    else:
        form = ProdutoForm(instance=produto)

    return render(
        request,
        'produto/form_produto.html',
        {'form': form, 'produto': produto},
    )


def deletar_produto(request, id):
    produto = get_object_or_404(Produto, id=id)
    if request.method == 'POST':
        if request.POST.get('acao') == 'deletar':
            produto.delete()
        return redirect('produto:home_produto')
    return render(request, 'produto/deletar_produto.html', {'produto': produto})


def listar_produto(request):
    produtos = Produto.objects.all().order_by('id')
    return render(request, 'produto/listar_produto.html', {'produtos': produtos})


def detalhar_produto(request, id):
    produto = get_object_or_404(Produto, id=id)
    return render(request, 'produto/detalhar_produto.html', {'produto': produto})
