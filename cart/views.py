from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def create_order(request):
    return HttpResponse('Шайдо, Навоий, Қўшчининг ўлими,')

def show_cart(request):
    return HttpResponse('Oʻtkan kunlar, Mehrobdan chayon, Шайдо, Навоий, Қўшчининг ўлими, Юлдузли тунлар, Боғдаги танго, Сароб, Қалъа, Олма боғи')