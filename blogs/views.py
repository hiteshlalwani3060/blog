from django.shortcuts import render, get_object_or_404, redirect
from .models import Blog, Category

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
