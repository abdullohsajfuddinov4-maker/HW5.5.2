from django.urls import path
from .views import list_products,detail_product
urlpatterns = [
    path('list_products/',list_products),
    path('detail_product/',detail_product)

]