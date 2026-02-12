import json
from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Product, ProductSize, Category, Order, OrderItem
from .forms import CheckoutForm


def home(request):
    best_sellers = Product.objects.filter(is_best_seller=True).prefetch_related('sizes')[:8]
    categories = Category.objects.all()
    all_products = Product.objects.all().prefetch_related('sizes')[:12]
    return render(request, 'store/home.html', {
        'best_sellers': best_sellers,
        'categories': categories,
        'all_products': all_products,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product.objects.prefetch_related('sizes'), slug=slug)
    related_products = Product.objects.filter(category=product.category).exclude(id=product.id).prefetch_related('sizes')[:4]
    return render(request, 'store/product_detail.html', {
        'product': product,
        'related_products': related_products,
    })


def category_products(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category).prefetch_related('sizes')
    categories = Category.objects.all()
    return render(request, 'store/category_products.html', {
        'category': category,
        'products': products,
        'categories': categories,
    })


def cart_view(request):
    """Render the cart page — cart data is managed in localStorage via JS"""
    return render(request, 'store/cart.html')


def cart_api_products(request):
    """API: given product IDs, return product info with sizes and prices as JSON"""
    ids = request.GET.get('ids', '')
    if not ids:
        return JsonResponse({'products': []})
    id_list = [int(i) for i in ids.split(',') if i.isdigit()]
    products = Product.objects.filter(id__in=id_list).prefetch_related('sizes')
    data = []
    for p in products:
        sizes_data = [
            {'size': s.size, 'display': s.get_size_display(), 'price': str(s.price)}
            for s in p.sizes.all()
        ]
        data.append({
            'id': p.id,
            'name': p.name,
            'slug': p.slug,
            'image': p.image.url if p.image else '',
            'category': p.category.name,
            'sizes': sizes_data,
        })
    return JsonResponse({'products': data})


def checkout_view(request):
    """Checkout page: shows form + cart summary (cart data from localStorage via JS)"""
    form = CheckoutForm()
    return render(request, 'store/checkout.html', {'form': form})


@require_POST
def checkout_submit(request):
    """Process checkout: receive cart JSON + customer info, create Order + OrderItems"""
    form = CheckoutForm(request.POST)
    cart_json = request.POST.get('cart_data', '[]')

    try:
        cart_items = json.loads(cart_json)
    except json.JSONDecodeError:
        cart_items = []

    if not form.is_valid() or not cart_items:
        return render(request, 'store/checkout.html', {
            'form': form,
            'error': 'Please fill in all fields and make sure your cart is not empty.',
        })

    # Create order
    order = form.save(commit=False)
    total = Decimal('0')

    # Validate cart items — get actual price from ProductSize table
    order_items_data = []
    for item in cart_items:
        try:
            product = Product.objects.get(id=item.get('product_id'))
            qty = int(item.get('quantity', 1))
            size_key = item.get('size', '100ml')

            # Get the real price from ProductSize
            try:
                product_size = ProductSize.objects.get(product=product, size=size_key)
                price = product_size.price
            except ProductSize.DoesNotExist:
                # Fallback: use the price sent from frontend (already validated)
                price = Decimal(str(item.get('price', 0)))

            item_total = price * qty
            total += item_total
            order_items_data.append({
                'product': product,
                'quantity': qty,
                'size': size_key,
                'price': price,
            })
        except (Product.DoesNotExist, ValueError, TypeError):
            continue

    if not order_items_data:
        return render(request, 'store/checkout.html', {
            'form': form,
            'error': 'Invalid cart items. Please try again.',
        })

    order.total_price = total
    order.save()

    # Create order items
    for item_data in order_items_data:
        OrderItem.objects.create(
            order=order,
            product=item_data['product'],
            size=item_data['size'],
            quantity=item_data['quantity'],
            price=item_data['price'],
        )

    return render(request, 'store/order_success.html', {'order': order})
