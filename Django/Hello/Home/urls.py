from django.urls import path
from Home import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Authentication
    path("", auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path("signup/", views.signup, name='signup'),
    path("logout/", auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    # Main Pages
    path("home/", views.index, name='Home'),
    path("about", views.about, name='about'),
    path("services", views.services, name='services'),
    path("contact", views.contact, name='contact'),
    path("data", views.data, name='data'),

    # Service Detail Pages
    path("service/ice-cream/", views.ice_cream_detail, name="ice_cream_detail"),
    path("service/softy/", views.softy_detail, name="softy_detail"),
    path("service/family-pack/", views.family_pack_detail, name="family_pack_detail"),
  
    # Product Detail Page
    path("product/<int:id>/", views.product_detail, name="product_detail"),
    
    # Cart System
    path("cart/", views.cart, name="cart"),
    path("add-to-cart/<int:id>/", views.add_to_cart, name="add_to_cart"),
    path("increase/<int:id>/", views.increase_cart, name="increase_cart"),
    path("decrease/<int:id>/", views.decrease_cart, name="decrease_cart"),
    path("remove/<int:id>/", views.remove_cart, name="remove_cart"),
]
