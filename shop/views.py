from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product
from .cart import Cart


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm_password')

        if password != confirm:
            messages.error(request, "Parollar mos emas")
            return render(request, 'register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Ushbu username band")
            return render(request, 'register.html')

        User.objects.create_user(username=username, password=password)
        messages.success(request, "Ro'yxatdan o'tdingiz. Endi login qiling.")
        return redirect('login')

    return render(request, 'register.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('product_list')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('product_list')
        else:
            messages.error(request, "Login yoki parol noto'g'ri")
            return render(request, 'login.html')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def product_list(request):
    products = Product.objects.all()
    # Savatchadagi mahsulotlar sonini o'tkazish
    cart = Cart(request)
    return render(request, 'product_list.html', {'products': products, 'cart': cart})


@login_required
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    return render(request, 'product_detail.html', {'product': product, 'cart': cart})


@login_required
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product)
    messages.success(request, f"{product.name} savatchaga qo'shildi")
    return redirect('product_list')


@login_required
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart_detail')


@login_required
def cart_detail(request):
    cart = Cart(request)
    return render(request, 'cart_detail.html', {'cart': cart})