from django.shortcuts import render

def index(request):
    print(' индекс ')
    return render(request, 'index.html')
