from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from .models import Product

def home_page(request):
    products = Product.objects.all()
    return render(request, 'app/home.html', {"products": products})

def about_page(request):
    return render(request, 'app/about.html')


# Product List
def galllery_page(request):
    products = Product.objects.all()
    return render(request, "app/gallery.html", {"products": products})

# Product Detail


def gallery_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, "app/gallery_detail.html", {"product": product})


def contact_page(request):
    return render(request, 'app/contact.html')

