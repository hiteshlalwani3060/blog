from django.shortcuts import render, redirect
from blogs.models import Category, Blog
from django.contrib.auth.decorators import login_required
from blogs.models import Category
from .forms import CategoryForm
from django.shortcuts import get_object_or_404

@login_required(login_url='login')
def dashboard(request):
    category_count = Category.objects.all().count()
    blog_count = Blog.objects.all().count()
    context = {
        "blog_count" : blog_count,
        "category_count": category_count
    }
    return render(request, 'dashboard/dashboard.html', context)


@login_required(login_url = 'login')
def categories(request):
    return render(request, 'dashboard/categories.html')

@login_required(login_url='login')
def add_category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categories')
        else:
            print(form.errors)

    form = CategoryForm()
    context = {
        'form':form
    }
    return render(request, 'dashboard/add_category.html', context)

def edit_category(request, pk):
    category = get_object_or_404(Category, pk = pk)
    form = CategoryForm(instance=category)
    context = {
        'form' : form,
        'category': category
    }
    return render(request, 'dashboard/edit_category.html', context)


def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect('categories')