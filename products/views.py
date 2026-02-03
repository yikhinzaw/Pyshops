from django.http import HttpResponse
from django.shortcuts import render
from .models import Product,Offer

# Create your views here.
def index(request):
        products = Product.objects.all()
        return  render(request, "index.html", {"products": products})

# Create your views here.
def new(request):
    return HttpResponse("This is new product page")
        #render(request, "index.html"))