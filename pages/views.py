from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from .forms import SubscriptionForm, ContactForm

# Create your views here.


@require_POST
def subscribe(request):
    """Обработка подписки на новости"""
    form = SubscriptionForm(request.POST)
    if form.is_valid():
        email = form.cleaned_data['email']
        # Здесь можно добавить сохранение в базу данных или отправку на email
        # Для примера просто возвращаем успешный ответ
        return JsonResponse({
            'success': True,
            'message': 'Спасибо за подписку! Мы будем присылать вам новости и скидки.'
        })
    return JsonResponse({
        'success': False,
        'message': 'Пожалуйста, введите корректный email.'
    }, status=400)


def about(request):
    """Страница О нас"""
    return render(request, "pages/about.html")

def delivery(request):
    """Страница Доставка"""
    return render(request, "pages/delivery.html")

def payment(request):
    """Страница Оплата"""
    return render(request, "pages/payment.html")

def contacts(request):
    """Страница Контакты"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Здесь можно добавить сохранение в базу данных или отправку на email
            # Для примера просто показываем сообщение об успехе
            messages.success(request, 'Спасибо за сообщение! Мы свяжемся с вами в ближайшее время.')
            form = ContactForm()
    else:
        form = ContactForm()
    
    return render(request, "pages/contacts.html", {'contact_form': form})

def privacy(request):
    """Страница Политика конфиденциальности"""
    return render(request, "pages/privacy.html")