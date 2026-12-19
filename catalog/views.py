from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    return render(request, 'catalog/home.html')


def contacts(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        telephone = request.POST.get('telephone')
        message = request.POST.get('message')
        return HttpResponse(f'{name}, ваше сообщение отправлено')
    return render(request, 'catalog/contacts.html')



