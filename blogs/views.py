from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Blog, Category
from django.db.models import Q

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
    context = {
        'single_blog' : single_blog
    }
    return render(request, 'blog.html', context)


def search(request):
    keyword = request.GET.get('keyword')
    search_ans = Blog.objects.filter(Q(title__icontains=keyword) | Q(short_description__icontains=keyword) | Q(blog_body__icontains=keyword), status = "Published")
    context = {'search_ans': search_ans,
               'keyword': keyword}
    return render(request, 'search.html', context)
