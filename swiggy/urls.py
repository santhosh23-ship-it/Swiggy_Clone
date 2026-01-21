from django.urls import path
from .import views
from django.conf import settings
from django.conf.urls.static import static
from .views import search_food,search_location, get_city
urlpatterns = [
    path("",views.home,name='home'),
    path("hotels/",views.hotelView,name='hotels'),
    path("foods/<int:id>/<str:name>", views.foodView, name="foods"),
    path("register/",views.register,name="register"),
    path("login/",views.LoginPage,name="login"),
    path("logout/",views.LogOut,name="logout"),
    path("add-to-cart/<int:food_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/", views.cart, name="cart"),
    path("increase/<int:id>/", views.increase_cart, name="increase_cart"),
    path("decrease/<int:id>/", views.decrease_cart, name="decrease_cart"),
    path("delete/<int:id>/", views.delete_cart, name="delete_cart"),
    path('search_food/', search_food, name='search_food'),
    path("search-location/", search_location),
    path("get-city/", get_city),
    path('checkout/', views.checkout, name='checkout'),
    path('place-order/', views.place_order, name='place_order'),
    path('order-success/', views.order_success, name='order_success'),
    path('hotel/<int:id>/', views.hotel_detail, name='hotel_detail'),
    path('offer/', views.offer, name='offer'),
    path('add-to-cart/<int:food_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),

    
]

if settings.DEBUG:
    urlpatterns +=static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)



