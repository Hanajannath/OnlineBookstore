from django import forms
from .models import*
class BookForm(forms.Form):
    title=forms.CharField(max_length=200,label="TITLE")
    author=forms.CharField(max_length=200,label="AUTHOR")
    category = forms.CharField(max_length=200,label="CATEGORY")
    price=forms.DecimalField(max_digits=6,decimal_places=2,label="PRICE")
    description=forms.CharField(widget=forms.Textarea,label="DESCRIPTION")
    image = forms.ImageField(required=False)
class CategoryForm(forms.ModelForm):
    class Meta:
        model=Category
        fields='__all__'
        labels={
            'category_name':'CATEGORY NAME',
            'cat_description':'DESCRIPTION'
        }
        widgets={
            'category_name': forms.TextInput(attrs={'class':'form-control','placeholder':'enter category name'}),
            'cat_description':forms.TextInput(attrs={'class':'form-control','placeholder':'enter category description'})
        }
        