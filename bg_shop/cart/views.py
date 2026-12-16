from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.utils.http import url_has_allowed_host_and_scheme
from django.db.models import F
from catalog.models import Product
from .models import CartItem

# Create your views here.
@login_required(login_url='account:login')
def cart_view(request):
    items = CartItem.objects.filter(user=request.user).select_related('product')

    total_price = sum(item.total_price for item in items)

    context = {
        'items': items,
        'total_price': total_price
    }

    return render(request, 'cart/cart.html', context)

@login_required(login_url='account:login')
@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    item, created = CartItem.objects.get_or_create(user=request.user, product=product)

    if not created:
        item.quantity = F('quantity') + 1
        item.save(update_fields=['quantity'])

    url = request.META.get('HTTP_REFERER')

    if url_has_allowed_host_and_scheme(url, {request.get_host()}, require_https=request.is_secure()):
        return redirect(url)

    return redirect('catalog:catalog')

@login_required(login_url='account:login')
@require_POST
def increase_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, user=request.user)

    item.quantity = F('quantity') + 1
    item.save(update_fields=['quantity'])

    return redirect('cart:cart')

@login_required(login_url='account:login')
@require_POST
def decrease_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, user=request.user)

    CartItem.objects.filter(id=item.id, quantity__gt=1).update(quantity=F('quantity') - 1)

    return redirect('cart:cart')

@login_required(login_url='account:login')
@require_POST
def remove_item(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, user=request.user)

    item.delete()
    return redirect('cart:cart')

@login_required(login_url='account:login')
@require_POST
def clear_cart(request):
    CartItem.objects.filter(user=request.user).delete()

    return redirect('cart:cart')