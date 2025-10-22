from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponseForbidden
from .models import Product
from .forms import ProductForm
import csv, io
from django.contrib.auth.decorators import login_required, user_passes_test
from decimal import Decimal, InvalidOperation
from django.contrib.auth.decorators import user_passes_test
from datetime import datetime


# def product_list(request):
#     """Public view: anyone can see products"""
#     products = Product.objects.all().order_by('name')[:200]
#     return render(request, 'inventory/product_list.html', {'products': products})

def product_list(request):
    initial_products = Product.objects.filter(is_featured=True).order_by('name')[:10]
    return render(request, 'inventory/product_list.html', {'initial_products': initial_products})



def autocomplete(request):
    q = request.GET.get('term','').strip()
    qs = Product.objects.filter(name__icontains=q)[:20]
    results = []
    for p in qs:
        results.append({
            'id': p.pk,   # <-- include the product ID
            'label': f"{p.name} - ₹{p.price} per {p.unit}",
            'value': p.name,
            'price': str(p.price),
            'unit': p.unit,
        })
    return JsonResponse(results, safe=False)



# Restrict modification views to staff users only
def staff_required(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(staff_required)
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'inventory/product_form.html', {'form': form, 'product': None})


@user_passes_test(staff_required)
def product_update(request, pk):
    """Only staff can update products"""
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'inventory/product_form.html', {'form': form, 'product': product})


@user_passes_test(staff_required)
def product_delete(request, pk):
    """Only staff can delete products"""
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
    return render(request, 'inventory/product_confirm_delete.html', {'product': product})


@user_passes_test(staff_required)
def upload_csv(request):
    """Only staff can bulk upload"""
    if request.method == 'POST' and request.FILES.get('file'):
        csv_file = request.FILES['file']
        if not csv_file.name.endswith('.csv'):
            return render(request, 'inventory/upload_csv.html', {'error': 'Please upload a .csv file'})

        data = csv_file.read().decode('utf-8')
        io_string = io.StringIO(data)
        reader = csv.reader(io_string)

        created = 0
        for row in reader:
            if not row:
                continue
            name = row[0].strip()
            price_str = row[1].strip() if len(row) > 1 else ''
            unit = row[2].strip() if len(row) > 2 else 'kg'

            if name and price_str:
                try:
                    price = Decimal(price_str)
                except InvalidOperation:
                    continue  # skip invalid price rows

                Product.objects.update_or_create(
                    name=name,
                    defaults={'price': price, 'unit': unit}
                )
                created += 1

        return redirect('product_list')

    return render(request, 'inventory/upload_csv.html')


@login_required
def invoice_view(request):
    context = {
        'today': datetime.now()
    }
    return render(request, 'inventory/invoice.html', context)