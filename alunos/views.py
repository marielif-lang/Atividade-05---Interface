from django.shortcuts import render

def listar(request):
    return render(request, 'alunos/listar.html')

def novo(request):
    return render(request, 'alunos/novo.html')

def detalhe(request):
    return render(request, 'alunos/detalhe.html')