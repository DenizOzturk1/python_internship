from django.shortcuts import render, redirect, HttpResponseRedirect
from .forms import PostForm, CommentForm
from post.models import Post
from django.contrib import messages
from django.urls import reverse
from django.utils.text import slugify
from django.db.models import Q
from django.core.paginator import Paginator


# post/views.py




from django.shortcuts import render, get_object_or_404, HttpResponsePermanentRedirect
from django.http import Http404


def post_index(request):
    posts = Post.objects.all().order_by("-created_at")
    query=request.GET.get("q")
    if query:
        posts=posts.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(user__first_name__icontains=query) |
            Q(user__last_name__icontains=query)
        ).distinct()

    paginator = Paginator(posts, 5)
    page_number = request.GET.get('sayfa')  # burası düzeltilmeli
    posts = paginator.get_page(page_number)

    

    context={
        "posts":posts,
    }

    return render(request, 'post/index.html', context)


def post_list(request):
    query=request.GET.get("q")
    if query:
        post_list=Post.objects.filter(
            Q(title__icontains=query) | 
            Q(content__icontains=query) |
            Q(user__first_name__icontains=query) |
            Q(user__last_name__icontains=query)
        ).distinct()
    else:
        post_list=Post.objects.all()
    
    paginator=Paginator(post_list,5)
    page_number = request.GET.get('sayfa')
    posts= paginator.get_page(page_number)

    context={
        "posts":posts,
    }

    return render(request, 'post/index.html', context)

def post_detail(request, slug):
    post= get_object_or_404(Post, slug=slug)

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user 
            comment.post = post         
            comment.save()
            return redirect(post.get_absolute_url())
    else:
        form = CommentForm()

    context={
        "post":post,
        "form":form
    }
    return render(request, 'post/detail.html',context)

   



def post_create(request):
    if not request.user.is_authenticated:
         raise Http404("sayfa bulunamadı")
         
    

    # if request.method == "POST":
    #     print(request.POST)

    # title=request.POST.get("title")
    # content=request.POST.get("content")
    # Post.objects.create(title=title, content=content)

    # if request.method == "POST":
    #     form=PostForm(request.POST)
    #     if form.is_valid():
    #         form.save()
    # else:
    #     form=PostForm()

    form = PostForm(request.POST or None, request.FILES or None)
    if form.is_valid():
            post=form.save(commit=False)
            post.user=request.user
            post.slug=slugify(post.title)
            post.save()
            messages.success(request, "Post başarıyla oluşturuldu")
            # return HttpResponseRedirect(reverse('post_detail', kwargs={'id': post.id}))
            return HttpResponseRedirect(post.get_absolute_url())


    context= {
        "form":form,
    }

    return render(request, 'post/form.html',context)



def post_update(request,slug):

    if not request.user.is_authenticated:
        raise Http404("sayfa bulunamadı")
     
    post= get_object_or_404(Post, slug=slug)
    form=PostForm(request.POST or None, request.FILES or None, instance=post)
    
    if form.is_valid():
        post = form.save(commit=False)
        post.slug = slugify(post.title)
        form.save()
        messages.success(request, "Post başarıyla update edildi")
        return HttpResponseRedirect(post.get_absolute_url())
        
    context= {
        "form":form
    }
    return render(request, 'post/form.html',context)



def post_delete(request,slug):

    if not request.user.is_authenticated:
        raise Http404("sayfa bulunamadı")
    
    post= get_object_or_404(Post, slug=slug)
    post.delete()
    return redirect('post_index')

  



# def post_index(request):
#     posts = Post.objects.all()
#     return render(request, 'post/index.html', {'posts': posts})

# def post_detail(request, id):
#     post = get_object_or_404(Post, id=id)
#     return render(request, 'post/detail.html', {'post': post})

# def post_create(request):
#     if request.method == "POST":
#         # formdan gelen veriyi kaydet
#         ...
#         return redirect('post_index')
#     return render(request, 'post/create.html')

# def post_update(request, id):
#     post = get_object_or_404(Post, id=id)
#     if request.method == "POST":
#         # formdan gelen veriyi güncelle
#         ...
#         return redirect('post_detail', id=post.id)
#     return render(request, 'post/update.html', {'post': post})

# def post_delete(request, id):
#     post = get_object_or_404(Post, id=id)
#     if request.method == "POST":
#         post.delete()
#         return redirect('post_index')
#     return render(request, 'post/delete.html', {'post': post})

# post/views.py


# Create your views here.
