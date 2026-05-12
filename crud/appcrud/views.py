from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm

from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import user_passes_test


# READ : afficher la liste des produits
def home(request):
    products = Product.objects.all()
    context = {
        'products': products
    }
    return render(request, 'home.html', context)


# CREATE : ajouter un produit
def create_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProductForm()

    context = {
        'form': form
    }
    return render(request, 'create_product.html', context)


# UPDATE : modifier un produit existant
def update_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProductForm(instance=product)

    context = {
        'form': form,
        'product': product
    }
    return render(request, 'update_product.html', context)


# DELETE : supprimer un produit
def delete_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.delete()
        return redirect('home')

    context = {
        'product': product
    }
    return render(request, 'delete_product.html', context)