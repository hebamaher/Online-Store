from django.shortcuts import render

# Create your views here.

products_list = [
    {
        "id": 1,
        "name": "Laptop",
        "image": "images/laptop.jpg",
        "price": 15000,
        "stock": 1
    },
    {
        "id": 2,
        "name": "Phone",
        "image": "images/phone.jpg",
        "price": 8000,
        "stock": 2
    },
    {
        "id": 3,
        "name": "Headset",
        "image": "images/headset.jpg",
        "price": 500,
        "stock": 3
    },
]

def index(request):
    return render(request, "products/index.html", {"products": products_list})

def details(request, product_id):
    product = None
    for p in products_list:
        if p["id"] == product_id:
            product = p
            break
    return render(request, "products/details.html", {"product": product})
