from django.shortcuts import render, redirect, get_object_or_404
from .models import foodCatogory, hotel, food, Cart, Order, OrderItem
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# location 

import requests
from django.http import JsonResponse


def home(request):
    categories = foodCatogory.objects.all()
    hotels = hotel.objects.all()
    return render(request, 'home.html', {
        'category': categories,
        'hotel': hotels
    })


def hotelView(request):
    hotels = hotel.objects.all()
    return render(request, 'hotel_page.html', {'hotel': hotels})


def foodView(request, id, name):
    foods = food.objects.filter(catogory=id)
    return render(request, 'food_page.html', {
        "food": name,
        "foods": foods
    })


def LoginPage(request):
    context = {"error": ""}

    if request.method == "POST":
        user = authenticate(
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            login(request, user)
            messages.success(request, "Login successful ✅")
            return redirect('home')
        else:
            context["error"] = "* Invalid username or password"

    return render(request, 'login.html', context)


def LogOut(request):
    logout(request)
    messages.success(request, "Logged out successfully 👋")
    return redirect('home')


def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "❌ Username already exists")
            return redirect('register')

        User.objects.create_user(
            username=username,
            first_name=firstname,
            last_name=lastname,
            email=email,
            password=password
        )

        messages.success(request, "🎉 Registration successful! Please login")
        return redirect('login')

    return render(request, 'register.html')


# ✅ FIXED CART LOGIC
@login_required
def add_to_cart(request, food_id):
    food_item = food.objects.get(id=food_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        food=food_item
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')


@login_required
def cart(request):
    items = Cart.objects.filter(user=request.user)
    total = sum(item.total_price() for item in items)

    return render(request, "cart.html", {
        "items": items,
        "total": total
    })


@login_required
def increase_cart(request, id):
    item = Cart.objects.get(id=id, user=request.user)
    item.quantity += 1
    item.save()
    return redirect('cart')


@login_required
def decrease_cart(request, id):
    item = Cart.objects.get(id=id, user=request.user)
    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()
    return redirect('cart')


@login_required
def delete_cart(request, id):
    Cart.objects.get(id=id, user=request.user).delete()
    return redirect('cart')

def search_food(request):
    query = request.GET.get('query')
    category_id = request.GET.get('category')

    foods = food.objects.all()
    categories = foodCatogory.objects.all()

    # 🔍 Search by food name
    if query:
        foods = foods.filter(name__icontains=query)

    # 🍕 Filter by category click
    if category_id:
        foods = foods.filter(catogory_id=category_id)

    context = {
        'foods': foods,
        'categories': categories,
        'query': query,
        'category_id': category_id
    }

    return render(request, 'search.html', context)


import requests
from django.http import JsonResponse

# 🔍 Search typed locations
def search_location(request):
    q = request.GET.get("q")

    url = "https://nominatim.openstreetmap.org/search"
    params = {
        "q": q,
        "format": "json",
        "addressdetails": 1,
        "limit": 5
    }

    headers = {"User-Agent": "SwiggyClone"}
    res = requests.get(url, params=params, headers=headers).json()

    return JsonResponse(res, safe=False)


# 📍 GPS location
def get_city(request):
    lat = request.GET.get("lat")
    lon = request.GET.get("lon")

    url = "https://nominatim.openstreetmap.org/reverse"
    params = {"lat": lat, "lon": lon, "format": "json"}

    headers = {"User-Agent": "SwiggyClone"}
    res = requests.get(url, params=params, headers=headers).json()

    city = res.get("display_name", "Unknown")
    return JsonResponse({"city": city})



@login_required
def checkout(request):
    cart_items = Cart.objects.filter(user=request.user)

    if not cart_items.exists():
        return redirect('cart')

    total = sum(item.food.price * item.quantity for item in cart_items)

    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total': total
    })



@login_required
def place_order(request):
    if request.method == "POST":
        payment_method = request.POST.get('payment')
        cart_items = Cart.objects.filter(user=request.user)

        total = sum(item.food.price * item.quantity for item in cart_items)

        order = Order.objects.create(
            user=request.user,
            total_price=total,
            payment_method=payment_method,
            status="Placed"
        )

        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                food=item.food,
                quantity=item.quantity,
                price=item.food.price
            )

        cart_items.delete()  # Clear cart

        return redirect('order_success')


@login_required
def order_success(request):
    return render(request, 'order_success.html')



def hotel_detail(request, id):
    hotel_obj = get_object_or_404(hotel, id=id)
    return render(request, 'hotel_detail.html', {'hotel': hotel_obj})

def offer(request):
    foods = food.objects.all()[:4]  # show 4 offers
    return render(request, 'offer.html', {'foods': foods})
