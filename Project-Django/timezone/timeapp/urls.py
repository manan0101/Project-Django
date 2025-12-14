
from django.urls import path
from . views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('' , index , name="index"),
    path('about/' , about , name="about"),
    path('blog_details/' , blog_details , name="blog_details"),
    path('blog/' , blog , name="blog"),
    path('add-to-cart/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('cart/' , cart , name="cart"),
    path('checkout/' , checkout , name="checkout"),
    path('confirmation/' , confirmation , name="confirmation"),
    path('contact/' , contact , name="contact"),
    path('elements/' , elements , name="elements"),
    path('login/' , login_user , name="login"),
    path('main/' , main , name="main"),
    path('product_details/' , product_details , name="product_details"),
    path('shop/' , shop , name="shop"),
    path('logout/', logout_user, name='logout'),
    path('register/', register_user, name='register'), 
    path('place-order/', place_order, name='place_order'),



    path('cart/increase/<int:item_id>/', increase_quantity, name='increase_quantity'),
    path('cart/decrease/<int:item_id>/', decrease_quantity, name='decrease_quantity'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

