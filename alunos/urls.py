from django.urls import path
from .views import listar, novo, detalhe

app_name = 'alunos'

urlpatterns = [
    path('listar/', listar, name='listar'),
    path('novo/', novo, name='novo'),
    path('detalhe/', detalhe, name='detalhe'),
]
