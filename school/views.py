from django.shortcuts import render
from .models import Curso, Aluno, Professor

def cursos_view(request):
    cursos = Curso.objects.select_related('professor').prefetch_related('alunos').all()
    
    return render(request, 'school/cursos.html', {'cursos': cursos})

def alunos_view(request):
    alunos = Aluno.objects.all()
    
    return render(request, 'school/alunos.html', {'alunos': alunos})

def professores_view(request):
    professores = Professor.objects.all()
    
    return render(request, 'school/professores.html', {'professores': professores})
