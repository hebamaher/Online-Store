from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse

from .forms import ProductForm, CategoryForm
from .models import Product, Category
from django.views import View
# Create your views here.

# products_list = [
#     {
#         "id": 1,
#         "name": "Laptop",
#         "image": "images/laptop.jpg",
#         "price": 15000,
#         "stock": 1
#     },
#     {
#         "id": 2,
#         "name": "Phone",
#         "image": "images/phone.jpg",
#         "price": 8000,
#         "stock": 2
#     },
#     {
#         "id": 3,
#         "name": "Headset",
#         "image": "images/headset.jpg",
#         "price": 500,
#         "stock": 3
#     },
# ]

# def index(request):
#     return render(request, "products/index.html", {"products": products_list})

# def details(request, product_id):
#     product = None
#     print(type(product_id))
#     for p in products_list:
#         if p["id"] == product_id:
#             product = p
#             return render(request, "products/details.html", {"product": product})
        
#     return HttpResponse("Product Not Found")

def product_list(request):
    products = Product.objects.all()
    return render(request, "products/list.html", {"products": products})

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, "products/details.html", {"product": product})

def product_create(request):
    categories = Category.objects.all()
    if request.method == "POST":
        # Product.add_to_class
        Product.objects.create(
            name=request.POST["name"],
            stock=request.POST["stock"],
            price=request.POST['price'],
            image=request.FILES['image'], # as we choose to upload image in the form, we need to access it from request.FILES instead of request.POST
            description=request.POST['description'],
            category_id=request.POST['category']
        )
        return redirect("products:list")
    return render(request, "products/create.html", {"categories": categories})

def product_delete(request, id):
    product = get_object_or_404(Product, id=id)
    product.delete()
    return redirect("products:list")

def product_edit(request, id):
    product = get_object_or_404(Product, id=id)
    categories = Category.objects.all()
    if request.method == "POST":
        product.name = request.POST["name"]
        product.stock = request.POST["stock"]
        product.price = request.POST['price']
        product.description = request.POST['description']
        product.category_id = request.POST['category']
        
        if 'image' in request.FILES:
            product.image = request.FILES['image']

        product.save()
        return redirect('products:detail', id=product.id)

    return render(request, 'products/edit.html', {'product': product, 'categories': categories})

class CategoryListView(View):
    def get(self, request):
        categories = Category.objects.all()
        return render(request, 'products/category_list.html', {'categories': categories})

class CategoryCreateView(View):
    def get(self, request):
        form = CategoryForm()
        return render(request, 'products/category_form.html', {'form': form})
    
    def post(self, request):
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
        return redirect("products:category_list")
    
class CategoryDetailView(View):
    def get(self, request, id):
        category = get_object_or_404(Category, id=id)
        products = Product.objects.filter(category=category)
        return render(request, 'products/category_details.html', {'category': category, 'products': products})
    
class CategoryEditView(View):
    def get(self, request, id):
        category = get_object_or_404(Category, id=id)
        form = CategoryForm(instance=category) # to fill the form with the current category data used in update/edit operations
        return render(request, 'products/category_form.html', {'form': form})
    
    def post(self, request, id):
        category = get_object_or_404(Category, id=id)
        form = CategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            form.save()
        return redirect("products:category_detail", id=category.id)
    
class CategoryDeleteView(View):
    def get(self, request, id):
        category = get_object_or_404(Category, id=id)
        category.delete()
        return redirect("products:category_list")    

    
    
