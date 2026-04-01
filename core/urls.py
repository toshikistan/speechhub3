from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/new/', views.post_edit, name='post_create'),
    path('blog/<slug:slug>/edit/', views.post_edit, name='post_edit'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('market/', views.product_list, name='product_list'),
    path('market/new/', views.product_create, name='product_create'),
    path('market/<slug:slug>/', views.product_detail, name='product_detail'),
    path('market/<slug:slug>/add/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('checkout/', views.checkout, name='checkout'),
    path('cabinet/', views.cabinet, name='cabinet'),
    path('signup/', views.signup, name='signup'),
]
