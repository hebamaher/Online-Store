from django import forms
from .models import Product, Category

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'stock', 'price', 'image', 'description', 'category']

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'logo']

    def clean_name(self):
        name = self.cleaned_data['name']
        if len(name) < 3:
            raise forms.ValidationError("Category name must be at least 3 characters.")
        return name

