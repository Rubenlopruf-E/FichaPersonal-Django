from django.urls import path
from . import views

urlpatterns = [
    path('', views.principal, name='principal'),
    path('fichas/', views.fichas_lista, name='fichas_lista'),
    path('ficha/crear/', views.ficha_crear, name='ficha_crear'),
    path('ficha/<int:pk>/editar/', views.ficha_editar, name='ficha_editar'),
    path('ficha/<int:pk>/', views.ficha_detalle, name='ficha_detalle'),
    path('ficha/<int:pk>/eliminar/', views.ficha_eliminar, name='ficha_eliminar'),
]


