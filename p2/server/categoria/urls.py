from django.urls import path
from . import views

app_name = 'categoria'
urlpatterns = [
    path('criar/', views.criar_categoria, name='criar_categoria'),
    path('editar/<int:id>/', views.editar_categoria, name='editar_categoria'),
    path('deletar/<int:id>/', views.deletar_categoria, name='deletar_categoria'),
    path('listar/', views.listar_categoria, name='listar_categoria'),
    path('detalhar/<int:id>/', views.detalhar_categoria, name='detalhar_categoria'),
    path('home/', views.home_categoria, name = 'home_categoria')
]