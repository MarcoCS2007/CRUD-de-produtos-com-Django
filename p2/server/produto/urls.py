from django.urls import path
from . import views

app_name = 'produto'
urlpatterns = [
    path('home/', views.home_produto, name='home_produto'),
    path('criar/', views.criar_produto, name='criar'),
    path('editar/<int:id>/', views.editar_produto, name='editar'),
    path('deletar/<int:id>/', views.deletar_produto, name='deletar'),
    path('listar/', views.listar_produto, name='listar'),
    path('detalhar/<int:id>/', views.detalhar_produto, name='detalhar'),
]