from django.urls import path
from .views import create_order,show_cart

urlpatterns = [
    path('create_order/',create_order),
    path('show_cart/',show_cart),
]