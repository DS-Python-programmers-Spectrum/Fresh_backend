from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse



def newfunc01(request):
    return render(request,"index.html")
# def loginfun(request):
#     return render(request,"login.html")
def indexfun(request):
    return render(request,"index.html")
def error(request):
    return render(request,"404.html")
def about(request):
    return render(request,"about.html")
def cart(request):
    return render(request,"cart.html")
def checkout(request):
    return render(request,"checkout.html")
def contact(request):
    return render(request,"contact.html")
def news(request):
    return render(request,"news.html")
# def shop(request):
#     return render(request,"shop.html")
# def signup(request):
#     return render(request,"signup.html")
def singlen(request):
    return render(request,"single-news.html")
def singlep(request):
    return render(request,"single-product.html")



# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .models import UserProfile

def signup(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm-password")

        # Validation
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('registerfun')

        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already exists")
            return redirect('signup')

        # Create User
        first_name = fullname.split()[0] if fullname else ""
        last_name = " ".join(fullname.split()[1:]) if len(fullname.split()) > 1 else ""
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )

        # Save profile info
        UserProfile.objects.create(user=user, mobile=mobile)

        messages.success(request, "Registration successful! Please login.")
        return redirect('loginfun')

    return render(request, "signup.html")


from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def loginfun(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        # Authenticate user (username is stored as email)
        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome, {user.first_name}!")
            return redirect('indexfun')  # change 'home' to your dashboard/home page route
        else:
            messages.error(request, "Invalid email or password")
            return redirect('loginfun')

    return render(request, "login.html")



from django.shortcuts import render
from .models import Product

def shop(request):
    products = Product.objects.all()
    return render(request, "shop.html", {"products": products})


def singlep(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, "single-product.html", {"product": product})


# views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product, CartItem
# @login_required
def cart(request):
    cart_items = CartItem.objects.all()
    cart_total = sum(item.total() for item in cart_items)
    return render(request, 'cart.html', {'cart_items': cart_items, 'cart_total': cart_total})

# @login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    cart_item, created = CartItem.objects.get_or_create(product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart')


def remove_from_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    cart_item = CartItem.objects.filter(product=product).first()
    if cart_item:
        cart_item.delete()
    return redirect('cart')
