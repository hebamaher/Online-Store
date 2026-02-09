from django.urls import path
from .views import  product_list, product_detail, product_delete, product_create, product_edit

app_name = "products"

urlpatterns = [
    # path("", index, name="index"),
    # path("<int:product_id>/", details, name="details"),
    path("", product_list, name="list"),
    path("/create", product_create, name="create"),
    path("<int:id>/delete", product_delete, name="delete"),
    path("<int:id>/detail", product_detail, name="detail"),
    path('<int:id>/edit/', product_edit, name='edit'),

]
