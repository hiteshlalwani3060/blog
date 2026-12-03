from django.shortcuts import render, redirect
from blogs.models import Category, Blog
from django.contrib.auth.decorators import login_required
from blogs.models import Category, Blog
from .forms import CategoryForm, BlogForm, AddUserForm, EditUserForm
from django.shortcuts import get_object_or_404
from django.template.defaultfilters import slugify
from django.contrib.auth.models import User

@login_required(login_url='login')
def dashboard(request):
    category_count = Category.objects.all().count()
    blog_count = Blog.objects.all().count()
    context = {
        "blog_count" : blog_count,
        "category_count": category_count
    }
    return render(request, 'dashboard/dashboard.html', context)


# categories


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


# Posts
def posts(request):
    posts = Blog.objects.all()
    context = {
        'posts':posts
    }
    return render(request,'dashboard/posts.html', context)

def add_post(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False) # Temporary saving it
            post.author = request.user
            title = form.cleaned_data['title']
            post.save()            
            post.slug = slugify(title) + '-' + str(post.id)
            post.save()
            return redirect('add_post')
    form = BlogForm()
    context = {
        'form':form
    }

    return render(request, 'dashboard/add_post.html', context)


def edit_post(request,pk):
    post = get_object_or_404(Blog, pk=pk)
    if request.method == "POST":
        form  = BlogForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            title = form.cleaned_data['title']
            post.slug = slugify(title) + '-' + str(post.id)
            post.save()
            return redirect('posts')

        else:
            print(form.errors)
 
    form  = BlogForm(instance=post)
    context = {
        'post':post,
        'form':form
    }
    return render(request, 'dashboard/edit_post.html', context)


def delete_post(request,pk):
    post = get_object_or_404(Blog, pk = pk)
    post.delete()
    return redirect('posts')


# users
def users(request):
    users = User.objects.all()
    context = {
        'users' : users
    }
    return render(request,'dashboard/users.html', context)

def add_user(request):
    if request.method == "POST":
        form = AddUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users')

        else:
            print(form.errors)
    form = AddUserForm()
    context = {
        'form':form
    }
    return render(request, 'dashboard/add_user.html', context)

def edit_user(request, pk):
    user = get_object_or_404(User, pk = pk)
    if request.method == "POST":
        form = EditUserForm(request.POST, instance = user)
        if form.is_valid():
            form.save()
            return redirect('users')

        else:
            print(form.errors)
    
    form = EditUserForm(instance = user)
    context = {
        'form':form,
        'user':user
    }

    return render(request, 'dashboard/edit_user.html', context)


def delete_user(request, pk):
    user = get_object_or_404(User, pk = pk)
    user.delete()
    return redirect('users')