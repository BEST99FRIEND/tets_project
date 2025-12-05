from django.shortcuts import render
from .models import Games

def home(request):
    
    return render(request, 'main/index.html')

def shop(request):
    category = request.GET.get('category')
    if category:
        games = Games.objects.filter(category__name=category)
    else:
        games = Games.objects.all()
    
    context = {
        'games': games,
        'selected_category': category
    }

    return render(request, 'main/shop.html', context)


def product_details(request):

    return render(request, 'main/product-details.html')

def contact(request):

    return render(request, 'main/contact.html')