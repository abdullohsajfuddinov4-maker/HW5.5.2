from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def list_products(request):
    return HttpResponse("mahsulotla")

def detail_product(request):
    return HttpResponse("nimadur")