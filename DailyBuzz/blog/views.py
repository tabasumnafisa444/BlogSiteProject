
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Post, Category
from .forms import PostForm


# Home Page
def home(request):
    categories = Category.objects.all()
    posts = Post.objects.all().order_by('-created_at')[:5]

    return render(request, 'blog/home.html', {
        'categories': categories,
        'posts': posts
    })


# All Posts
def post_list(request):
    posts = Post.objects.all().order_by('-created_at')

    return render(request, 'blog/post_list.html', {
        'posts': posts
    })


# Category Wise Posts
def category_posts(request, category_id):
    category = get_object_or_404(Category, id=category_id)

    posts = Post.objects.filter(
        category=category
    ).order_by('-created_at')

    return render(request, 'blog/category_posts.html', {
        'category': category,
        'posts': posts
    })


# Post Details
def post_detail(request, id):
    post = get_object_or_404(Post, id=id)

    return render(request, 'blog/post_detail.html', {
        'post': post
    })


# Create Post
@login_required
def create_post(request):

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()

            return redirect('post_list')

    else:
        form = PostForm()

    return render(request, 'blog/post_form.html', {
        'form': form
    })


# Update Post
@login_required
def update_post(request, id):
    post = get_object_or_404(
        Post, id=id, author=request.user
    )

    if request.method == 'POST':
        form = PostForm(
            request.POST,
            request.FILES,
            instance=post
        )

        if form.is_valid():
            form.save()
            return redirect('post_detail', id=post.id)

    else:
        form = PostForm(instance=post)

    return render(request, 'blog/post_form.html', {
        'form': form
    })


# Delete Post
@login_required
def delete_post(request, id):
    post = get_object_or_404(
        Post, id=id, author=request.user
    )

    if request.method == 'POST':
        post.delete()
        return redirect('post_list')

    return render(request, 'blog/post_confirm_delete.html', {
        'post': post
    })

