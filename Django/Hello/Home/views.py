from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from datetime import datetime

from Home.models import Contact
from Home.forms import CustomUserCreationForm


# -------------------------------
# CART UTILITY
# -------------------------------

def get_cart(request):
    return request.session.get("cart", {})

def save_cart(request, cart):
    request.session["cart"] = cart
    request.session.modified = True

def get_cart_count(request):
    cart = request.session.get('cart', {})
    return sum(cart.values())


# -------------------------------
# DEFAULT PAGES
# -------------------------------

@login_required
def index(request):
    return render(request, "index.html", {
        "cart_count": get_cart_count(request),
        "variable1": "Harry is great",
        "variable2": "Rohan is great",
    })


@login_required
def about(request):
    return render(request, "about.html", {"cart_count": get_cart_count(request)})


@login_required
def services(request):
    return render(request, "services.html", {"cart_count": get_cart_count(request)})


@login_required
def contact(request):
    if request.method == "POST":
        contact = Contact(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            desc=request.POST.get('desc'),
            date=datetime.today()
        )
        contact.save()
        messages.success(request, "Your message has been sent!")

    return render(request, "contact.html", {"cart_count": get_cart_count(request)})


@login_required
def data(request):
    return render(request, "data.html", {
        "detail": Contact.objects.all(),
        "cart_count": get_cart_count(request),
    })


# -------------------------------
# SIGNUP
# -------------------------------

def signup(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please login.")
            return redirect("login")

        return render(request, "signup.html", {"form": form})

    return render(request, "signup.html", {"form": CustomUserCreationForm()})


# -------------------------------
# SERVICE DETAIL PAGES
# -------------------------------

@login_required
def ice_cream_detail(request):
    return render(request, "service_icecream.html", {"cart_count": get_cart_count(request)})

@login_required
def softy_detail(request):
    return render(request, "service_softy.html", {"cart_count": get_cart_count(request)})

@login_required
def family_pack_detail(request):
    return render(request, "service_family.html", {"cart_count": get_cart_count(request)})

# -------------------------------
# NEW PRODUCT DETAIL PAGE
# -------------------------------

@login_required
def product_detail(request, id):
    product = PRODUCTS.get(id)

    if not product:
        messages.error(request, "Product not found!")
        return redirect("Home")

    context = {
        "product": product,
        "id": id,
        "cart_count": get_cart_count(request),
    }
    return render(request, "product_detail.html", context)

# -------------------------------
# CART SYSTEM (FINAL + CLEAN)
# -------------------------------

PRODUCTS = {
    1: {"name": "Chocolate Cone", "image": "card1.jpg", "price": 120, "desc": "Rich chocolate ice cream."},
    2: {"name": "Fruit Sundae", "image": "card2.jpg", "price": 150, "desc": "Refreshing sundae."},
    3: {"name": "Jar Ice Cream", "image": "card3.jpg", "price": 180, "desc": "Layered dessert."},
    4: {"name": "Vanilla Float", "image": "card4.jpg", "price": 110, "desc": "Classic vanilla float."},
}


@login_required
def add_to_cart(request, id):
    cart = get_cart(request)

    if str(id) in cart:
        cart[str(id)] += 1
    else:
        cart[str(id)] = 1

    save_cart(request, cart)
    messages.success(request, "Item added to cart!")
    return redirect("cart")


@login_required
def cart(request):
    cart_data = get_cart(request)
    items = []
    total_amount = 0

    for pid, qty in cart_data.items():
        p = PRODUCTS.get(int(pid))
        if not p:
            continue

        item = p.copy()
        item["id"] = int(pid)
        item["qty"] = qty
        item["total"] = qty * p["price"]

        total_amount += item["total"]
        items.append(item)

    return render(request, "cart.html", {
        "items": items,
        "total_amount": total_amount,
        "cart_count": get_cart_count(request),
    })


@login_required
def increase_cart(request, id):
    cart = get_cart(request)
    cart[str(id)] += 1
    save_cart(request, cart)
    return redirect("cart")


@login_required
def decrease_cart(request, id):
    cart = get_cart(request)
    if cart[str(id)] > 1:
        cart[str(id)] -= 1
    else:
        del cart[str(id)]
    save_cart(request, cart)
    return redirect("cart")


@login_required
def remove_cart(request, id):
    cart = get_cart(request)

    if str(id) in cart:
        del cart[str(id)]

    save_cart(request, cart)
    return redirect("cart")
