from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, HttpResponseRedirect
from .models import Blog, Category, Comments
from django.db.models import Q
from blog_main.forms import RegistrationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth

def posts_by_category(request, category_id):
    posts = Blog.objects.filter(category = category_id)
    # step 1
    category = get_object_or_404(Category, pk = category_id)

    # step 2
    # try:
    #     category = Category.objects.get(pk = category_id)
    # except:
    #     return redirect('home')

    context = {
        'posts' : posts,
        'category': category
    }
    return render(request, 'posts_by_category.html', context)

def blogs(request, slug):
    single_blog  = get_object_or_404(Blog, slug = slug, status = "Published")
    if request.method == "POST":
        comment = Comments()
        comment.user = request.user
        comment.blog = single_blog
        comment.comment = request.POST['comment']
        comment.save()
        return HttpResponseRedirect(request.path_info)
    
    comments = Comments.objects.filter(blog = single_blog)
    context = {
        'single_blog' : single_blog,
        'comments': comments
    }
    return render(request, 'blog.html', context)


def search(request):
    keyword = request.GET.get('keyword')
    search_ans = Blog.objects.filter(Q(title__icontains=keyword) | Q(short_description__icontains=keyword) | Q(blog_body__icontains=keyword), status = "Published")
    context = {'search_ans': search_ans,
               'keyword': keyword}
    return render(request, 'search.html', context)
 

def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('register')

        else:
            return HttpResponse(f'<h2> {form.errors} </h2>')
    else:
        form = RegistrationForm()

    context = {
        "form" : form
    }
    return render(request, 'register.html', context)


def login(request):
    if request.method == "POST":    
        form = AuthenticationForm(request, request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = auth.authenticate(username= username, password= password)
            if user is not None:
                auth.login(request, user)

            else:
                return form.errors
            
            return redirect('home')

        else:
            context = {
                'form':form
            }
            return render(request, "login.html", context)
        
    form  = AuthenticationForm()
    context = {
        'form': form
    }
    return render(request, 'login.html', context)


def logout(request):
    auth.logout(request)
    return redirect('home')