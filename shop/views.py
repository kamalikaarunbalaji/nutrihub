from django.shortcuts import render,redirect
from . models import *
from django.contrib import messages

# Create your views here.
def home(request):
    categories = category.objects.filter(is_active=True)
    products = Product.objects.filter(is_active=True)
    return render(request, "shop/index.html", {"categories": categories, "products": products})

def about(request):
    return render(request, "shop/Aboutus.html")

def collections(request):
    categories = category.objects.filter(is_active=True)
    return render(request, "shop/collections.html", {"categories": categories})

def collectionsview(request, name):
    if category.objects.filter(name=name, is_active=True).exists():
        products = Product.objects.filter(category__name=name, is_active=True)
        return render(request, "shop/product/index.html", {"products": products, "category_name": name})
    else:
        messages.warning(request, "No such category found")
        return redirect('collections')

def productdetails(request, cname, pname):
    product = Product.objects.filter(name=pname, category__name=cname, is_active=True).first()
    if product:
        return render(request, "shop/product/index.html", {"products": [product], "category_name": cname})
    messages.error(request, "No such product found")
    return redirect('collections')
  
def contact(request):
    return render(request, "shop/contact.html")