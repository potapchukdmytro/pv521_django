from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db import transaction
from .forms import OrderForm
from cart.models import CartItem
from .models import Order, OrderItem

# Create your views here.
@login_required(login_url='account:login')
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    context = {
        'order': order
    }

    return render(request, 'checkout/success.html', context)

@login_required(login_url='account:login')
def checkout_view(request):
    items = CartItem.objects.filter(user=request.user).select_related('product')

    if not items:
        return redirect('catalog:catalog')

    total_price = sum(item.total_price for item in items)

    if request.method == 'POST':
        form = OrderForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                order = form.save(commit=False)

                order.user = request.user
                order.total_price = total_price

                order.save()

                order_items = []

                for item in items:
                    order_items.append(OrderItem(
                        order = order,
                        product = item.product,
                        product_name = item.product.name,
                        price = item.product.price,
                        quantity = item.quantity
                    ))

                OrderItem.objects.bulk_create(order_items)

                CartItem.objects.filter(user=request.user).delete()

            return redirect('orders:success', order.id)
    else:
        form = OrderForm(initial={
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
            'email': request.user.email
        })

    context = {
        'form': form,
        'items': items,
        'total_price': total_price
    }

    return render(request, 'checkout/checkout.html', context)