# from django.shortcuts import render , redirect
# from django.contrib.auth import authenticate , login
# from django.contrib.auth import logout
# from django.contrib import messages
# from django.contrib.auth.models import User
# from .models import Product
# from django.shortcuts import get_object_or_404
# from django.contrib.auth.decorators import login_required
# from .models import Product, Cart, CartItem


# # Create your views here.

# def index(request):
#     if 'login_success' in request.session:
#         del request.session['login_success']
#     return render(request , 'index.html')


# def about(request):
#     return render(request , 'about.html')

# def blog_details(request):
#     return render(request , 'blog_details.html')

# def blog(request):
#     return render(request , 'blog.html')

# @login_required(login_url='login')
# def cart(request):
#     cart, created = Cart.objects.get_or_create(user=request.user)
#     cart_items = cart.items.all()

#     total = sum(item.total_price() for item in cart_items)

#     return render(request, 'cart.html', {
#         'cart_items': cart_items,
#         'total': total
#     })


# def checkout(request):
#     return render(request , 'checkout.html')

# def confirmation(request):
#     return render(request , 'confirmation.html')

# def contact(request):
#     return render(request , 'contact.html')

# def elements(request):
#     return render(request , 'elements.html')


# def main(request):
#     return render(request , 'main.html')

# def product_details(request):
#     return render(request , 'product_details.html')

# def shop(request):
#     products = Product.objects.all()
#     return render(request, 'shop.html', {'products': products})

# def login_user(request):
#     print("Login page called:", request.method)
#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")

#         user = authenticate(request, username=username , password=password)

#         if user is not None:
#             login(request,user)
#             request.session['login_success'] = True
#             return redirect('index')
#         else:
#             return render(request,"login.html",{
#                 "error":"Invalid Usename or Password"
#             })
#     return render(request , 'login.html')

# def logout_user(request):
#     logout(request)   # destroys session
#     return redirect('login')  # send user back to login page



# def register_user(request):
#     if request.method == "POST":
#         username = request.POST.get('username')
#         email = request.POST.get('email')
#         password1 = request.POST.get('password1')
#         password2 = request.POST.get('password2')

#         # validations
#         if password1 != password2:
#             messages.error(request, "Passwords do not match")
#             return redirect('register')

#         if User.objects.filter(username=username).exists():
#             messages.error(request, "Username already exists")
#             return redirect('register')

#         if User.objects.filter(email=email).exists():
#             messages.error(request, "Email already exists")
#             return redirect('register')

#         # create user
#         user = User.objects.create_user(
#             username=username,
#             email=email,
#             password=password1
#         )
#         user.save()

#         messages.success(request, "Account created successfully! Please login.")
#         return redirect('login')

#     return render(request, 'register.html')



    

# @login_required(login_url='login')
# def add_to_cart(request, product_id):
#     product = get_object_or_404(Product, id=product_id)

#     cart, created = Cart.objects.get_or_create(user=request.user)

#     cart_item, created = CartItem.objects.get_or_create(
#         cart=cart,
#         product=product
#     )

#     if not created:
#         cart_item.quantity += 1

#     cart_item.save()
#     return redirect('cart')

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from .models import *


# ================= HOME =================
def index(request):
    return render(request, 'index.html')


# ================= STATIC PAGES =================
def about(request):
    return render(request, 'about.html')


def blog(request):
    return render(request, 'blog.html')


def blog_details(request):
    return render(request, 'blog_details.html')


def contact(request):
    return render(request, 'contact.html')


def elements(request):
    return render(request, 'elements.html')


@login_required(login_url='login')
def checkout(request):
    cart = Cart.objects.get(user=request.user)
    items = cart.items.all()
    total = sum(item.total_price() for item in items)

    return render(request, 'checkout.html', {
        'items': items,
        'total': total
    })


def confirmation(request):
    return render(request, 'confirmation.html')


def main(request):
    return render(request, 'main.html')


def product_details(request):
    return render(request, 'product_details.html')


# ================= SHOP =================
def shop(request):
    products = Product.objects.all()
    return render(request, 'shop.html', {'products': products})


# ================= AUTH =================
def login_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            # messages.success(request, "Login successful")
            return redirect('index')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, 'login.html')


def logout_user(request):
    logout(request)
    # messages.success(request, "Logout successful")
    return redirect('login')


def register_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )
        user.save()

        messages.success(request, "Account created successfully. Please login.")
        return redirect('login')

    return render(request, 'register.html')


# ================= CART =================
@login_required(login_url='login')
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart, created = Cart.objects.get_or_create(user=request.user)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    if not created:
        cart_item.quantity += 1

    cart_item.save()
    # messages.success(request, "Product added to cart")
    return redirect('cart')


@login_required(login_url='login')
def cart(request):
    cart = Cart.objects.filter(user=request.user).first()

    if cart:
        items = cart.items.all()
        total = sum(item.total_price() for item in items)
    else:
        items = []
        total = 0

    return render(request, 'cart.html', {
        'items': items,
        'total': total
    })








@login_required(login_url='login')
def increase_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.quantity += 1
    item.save()
    return redirect('cart')


@login_required(login_url='login')
def decrease_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()   # quantity 1 se kam hui to remove

    return redirect('cart')


@login_required(login_url='login')
def place_order(request):
    if request.method == "POST":
        payment_method = request.POST.get('payment_method')

        cart = Cart.objects.get(user=request.user)
        items = cart.items.all()
        total = sum(item.total_price() for item in items)

        # Create Order
        order = Order.objects.create(
            user=request.user,
            total_amount=total,
            payment_method=payment_method
        )

        # clear cart
        items.delete()

        return render(request, 'bill.html', {
            'order': order
        })
