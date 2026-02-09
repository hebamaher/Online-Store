from django.urls import path
# from .views import CategoryEditView, product_list, product_detail, product_delete, product_create, product_edit, CategoryCreateView, CategoryListView, CategoryDetailView, CategoryDeleteView
from .views import *

app_name = 'products'

urlpatterns = [
    # path("", index, name="index"),
    # path("<int:product_id>/", details, name="details"),
    path("", product_list, name="list"),
    path("create/", product_create, name="create"),
    path("<int:id>/delete", product_delete, name="delete"),
    path("<int:id>/detail", product_detail, name="detail"),
    path('<int:id>/edit/', product_edit, name='edit'),
    path("category/", CategoryListView.as_view(), name="category_list"),
    path("category/create/", CategoryCreateView.as_view(), name="category_create"),
    path("category/<int:id>/", CategoryDetailView.as_view(), name="category_detail"),
    path("category/<int:id>/edit/", CategoryEditView.as_view(), name="category_edit"),
    path("category/<int:id>/delete/", CategoryDeleteView.as_view(), name="category_delete"),
]
