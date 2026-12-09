from django.shortcuts import render, get_object_or_404
from .models import Product, Genre

# Create your views here.
def catalog(request):
    products = Product.objects.select_related('genre').all()
    genres = Genre.objects.all()

    # sorting
    sort = request.GET.get('sort', '')

    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'rating':
            products = products.order_by('-rating')
    elif sort == 'name':
            products = products.order_by('name')

    context = { 'products': products, 'genres': genres }

    return render(request, 'products/catalog.html', context)

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)

    context = {
         'product': product
    }

    return render(request, 'products/product_detail.html', context)