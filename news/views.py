from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from django.core.paginator import Paginator
from .forms import PostForm

def news_list(request):
    posts = Post.objects.all().order_by('-created_at')
    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'news/post_list.html', {
        'posts': page_obj,
        'page_obj': page_obj,
        })

def news_detail(request, pk):
    posts = get_object_or_404(Post, id=pk)
    return render(request, 'news/post_detail.html', {'posts': posts})


def news_search(request):
    posts = Post.objects.all().order_by('-created_at')
    title = request.GET.get('title')
    author = request.GET.get('author')
    date_from = request.GET.get('date_from')

    if title:
        posts = posts.filter(title__icontains=title)

    if author:
        posts = posts.filter(author__username__icontains=author)

    if date_from:
        posts = posts.filter(date__gte=date_from)

    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'news/post_search.html', {
        'posts': page_obj,
        'page_obj': page_obj,
    })


def news_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)

        if form.is_valid():
            post = form.save(commit=False)
            post.type = "NW"
            post.save()

            return redirect("news_list")
    else:
        form = PostForm()

    return render(request, "news/post_form.html", {"form": form})
    

def news_edit(request, pk):
    post = get_object_or_404(Post, pk=pk, type="NW")

    if request.method == "POST":
        form = PostForm(request.POST, instance=post)

        if form.is_valid():
            form.save()
            return redirect("news_detail", pk=pk)
    else:
        form = PostForm(instance=post)

    return render(request, "news/post_form.html", {"form": form})
    

def news_delete(request, pk):
    post = get_object_or_404(Post, pk=pk, type="NW")

    if request.method == "POST":
        post.delete()
        return redirect("news_list")
    
    return render(request, "news/post_confirm_delete.html", {"post": post})


def article_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)

        if form.is_valid():
            post = form.save(commit=False)
            post.type = "AR"
            post.save()

            return redirect("news_list")
    else:
            form = PostForm()

    return render(request, "news/post_form.html", {"form": form})
    

def article_edit(request, pk):
    post = get_object_or_404(Post, pk=pk, type="AR")

    form = PostForm(request.POST or None, instance=post)

    if form.is_valid():
        form.save()
        return redirect("news_detail", pk=pk)
    
    return render(request, "news/post_form.html", {"form": form})


def article_delete(request, pk):
    post = get_object_or_404(Post, pk=pk, type="AR")

    if request.method == "POST":
        post.delete()
        return redirect("news_list")
    
    return render(request, "news/post_confirm_delete.html", {"post": post})



