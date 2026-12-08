from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from blog.models import Blog
from blog.forms import BlogForm
from django.core.paginator import Paginator
from django.db.models import F



def search_view(request):
    query = request.GET.get('q', '')
    if query:
        blog = Blog.objects.filter(title__icontains=query)
    else:
        return HttpResponse('Блог не найден!')

    return render(request, 'blog_list.html', {'blog_list': blog})





#create
def create_blog_view(request):
    if request.method == "POST":
        form_obj = BlogForm(request.POST, request.FILES)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('/')
    else:
        form_obj = BlogForm()

    return render(request, 'create_blog.html', {'form': form_obj})




#read

def blog_mem_detail_view(request, id):
    if request.method == "GET":
        blog_id = get_object_or_404(Blog, id=id)
        views_blog = request.session.get('viewed_blog', [])
        if id not in views_blog:
            blog_id.views = F('views') + 1
            blog_id.save()
            blog_id.refresh_from_db()
        views_blog.append(id)
        request.session['viewed_blog'] = views_blog
    return render(request, 'blog_detail.html', {'blog_id': blog_id})


def blog_mem_view(request):
    if request.method == "GET":
        blog = Blog.objects.all().order_by('-id')
        paginator_blog = Paginator(blog, 2)
        page = request.GET.get('page')
        page_obj = paginator_blog.get_page(page)
    return render(request, 'blog_list.html', {'blog_list': page_obj})



#update
def update_blog_view(request,id):
    blog_id = get_object_or_404(Blog, id=id)
    if request.method == "POST":
        form_obj = BlogForm(request.POST, request.FILES, instance=blog_id)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('/')
    else:
        form_obj = BlogForm(instance=blog_id)
    return render(request, 'update_blog.html', {'form': form_obj, 
                                                'blog_id': blog_id})


#delete

def delete_blog_view(request,id):
     blog_id = get_object_or_404(Blog, id=id)
     blog_id.delete()
     return redirect('/')







def hello_world_view(request):
    if request.method == "GET":
        return HttpResponse('Привет это мой первый проект на Django')

def about_me_view(request):
    if request.method == "GET":
        return HttpResponse('Меня зовут Радомир, мне 29 лет, Я Backend Dev')