from django.shortcuts import render, get_object_or_404
from .models import Post   # لو عندك موديل Post

def index(request):
    posts = Post.objects.all().order_by('-created_at')  # آخر البوستات
    return render(request, 'blog/index.html', {'posts': posts})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, 'blog/post_detail.html', {'post': post})

def about(request):
    return render(request, 'blog/about.html')

def posts(request):
    all_posts = Post.objects.all().order_by('-created_at')  # عرض كل البوستات
    return render(request, 'blog/posts.html', {'posts': all_posts})