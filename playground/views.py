from django.shortcuts import render
from store.models import Product
from django.db.models import F

# Create your views here.

def say_hello(request):
    query_set = Product.objects.order_by('inventory')
    
    return render(request, 'index.html',{'data':query_set})
