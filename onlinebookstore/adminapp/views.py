from django.shortcuts import render,redirect

from.models import*
from .forms import CategoryForm,BookForm
# Create your views here.
def add_book(request):
    form=BookForm()
    if request.method=="POST":
        form=BookForm(request.POST,request.FILES)
        if form.is_valid():
            title=form.cleaned_data['title']
            author=form.cleaned_data['author']
            category_name=form.cleaned_data['category']
            price=form.cleaned_data['price']
            description=form.cleaned_data['description']
            image=form.cleaned_data.get('image')
            category_obj=Category.objects.get(category_name=category_name)
            Book.objects.create(
                title=title,
                author=author,
                category=category_obj,
                price=price,
                description=description,
                image=image
             )
    return render(request,'adminapp/addbook.html',{'form':form})

def add_category(request):
    if request.method=="POST":
        form=CategoryForm(request.POST)
        if form.is_valid():
            form.save()
        return render(request,'adminapp/add_category.html',{'form':form})
    else:
        form=CategoryForm
    return render(request,'adminapp/add_category.html',{'form':form})

def book_list(request): 
    books = Book.objects.all()
    return render(request,'adminapp/book_list.html',{'books':books})
def edit_book(request, id): 
    book = Book.objects.get(id=id)
    if request.method == 'POST': 
        form = BookForm(request.POST) 
        if form.is_valid(): 
            book.title = form.cleaned_data['title']
            book.author = form.cleaned_data['author']
            book.category = form.cleaned_data['category']
            book.price = form.cleaned_data['price']
            book.description = form.cleaned_data['description']
            book.save()
            return redirect('book_list')
    else: 
        form = BookForm(initial={
            'title': book.title,
            'author': book.author,
            'category': book.category,
            'price': book.price,
            'description': book.description
        })

    return render(request, 'adminapp/edit_book.html', {'form': form}) 
def delete_book(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('adminapp/book_list.html')