from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from blog.models import Blog
from blog.forms import BlogForm
from django.core.paginator import Paginator
from django.db.models import F
from django.views import generic


class SearchView(generic.ListView):
    template_name = 'blog_list.html'
    context_object_name = 'blog_list'
    model = Blog

    def get_queryset(self):
        return self.model.objects.filter(title__icontains=self.request.GET.get('q'))
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q')
        return context



# def search_view(request):
#     query = request.GET.get('q', '')
#     if query:
#         blog = Blog.objects.filter(title__icontains=query)
#     else:
#         return HttpResponse('Блог не найден!')

#     return render(request, 'blog_list.html', {'blog_list': blog})



#create
class CreateBlogView(generic.CreateView):
    template_name = 'create_blog.html'
    form_class = BlogForm
    success_url = '/'

    def form_valid(self, form):
        return super(CreateBlogView, self).form_valid(form=form)



# def create_blog_view(request):
#     if request.method == "POST":
#         form_obj = BlogForm(request.POST, request.FILES)
#         if form_obj.is_valid():
#             form_obj.save()
#             return redirect('/')
#     else:
#         form_obj = BlogForm()

#     return render(request, 'create_blog.html', {'form': form_obj})




#read

class BlogMemDetailView(generic.DetailView):
    model = Blog
    template_name = 'blog_detail.html'
    context_object_name = 'blog_id'
    pk_url_kwarg = 'id'


    def get_object(self, queryset = None):
        obj = super().get_object(queryset)
        request = self.request
        views_blog = request.session.get('viewed_blog', [])

        if obj.pk not in views_blog:
            self.model.objects.filter(pk=obj.pk).update(views=F('views')+1)
            views_blog.append(obj.pk)
            request.session['viewed_blog'] = views_blog
            obj.refresh_from_db()
        return obj




# def blog_mem_detail_view(request, id):
#     if request.method == "GET":
#         blog_id = get_object_or_404(Blog, id=id)
#         views_blog = request.session.get('viewed_blog', [])
#         if id not in views_blog:
#             blog_id.views = F('views') + 1
#             blog_id.save()
#             blog_id.refresh_from_db()
#         views_blog.append(id)
#         request.session['viewed_blog'] = views_blog
#     return render(request, 'blog_detail.html', {'blog_id': blog_id})



class BlogMemView(generic.ListView):
    template_name = 'blog_list.html'
    context_object_name = 'blog_list'
    paginate_by = 2
    model = Blog
   
    def get_queryset(self):
        return self.model.objects.all().order_by("-id")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['blog_list'] = context['page_obj']
        return context
    
    



# def blog_mem_view(request):
#     if request.method == "GET":
#         blog = Blog.objects.all().order_by('-id')
#         paginator_blog = Paginator(blog, 2)
#         page = request.GET.get('page')
#         page_obj = paginator_blog.get_page(page)
#     return render(request, 'blog_list.html', {'blog_list': page_obj})



#update
class UpdateBlogView(generic.UpdateView):
    template_name = 'update_blog.html'
    form_class = BlogForm
    success_url = '/'
    context_object_name = 'blog_id'
    model = Blog

    def get_object(self, **kwargs):
        blog_id = self.kwargs.get('id')
        return get_object_or_404(self.model, id=blog_id)

    def form_valid(self, form):
        return super(UpdateBlogView, self).form_valid(form=form)



# def update_blog_view(request,id):
#     blog_id = get_object_or_404(Blog, id=id)
#     if request.method == "POST":
#         form_obj = BlogForm(request.POST, request.FILES, instance=blog_id)
#         if form_obj.is_valid():
#             form_obj.save()
#             return redirect('/')
#     else:
#         form_obj = BlogForm(instance=blog_id)
#     return render(request, 'update_blog.html', {'form': form_obj, 
#                                                 'blog_id': blog_id})


#delete

class DeleteBlogView(generic.DeleteView):
    template_name = 'confirm_delete.html'
    success_url = '/'
    model = Blog
    context_object_name = 'blog_id'

    def get_object(self, **kwargs):
        blog_id = self.kwargs.get('id')
        return get_object_or_404(self.model, id=blog_id)


# def delete_blog_view(request,id):
#      blog_id = get_object_or_404(Blog, id=id)
#      blog_id.delete()
#      return redirect('/')





class HelloWorldView(generic.View):
    def get(self, request):
        return HttpResponse('Привет это мой первый проект на Django')


# def hello_world_view(request):
#     if request.method == "GET":
#         return HttpResponse('Привет это мой первый проект на Django')





class AboutMeView(generic.View):
    def get(self, request):
        return HttpResponse('Меня зовут Радомир, мне 29 лет, Я Backend Dev')



# def about_me_view(request):
#     if request.method == "GET":
#         return HttpResponse('Меня зовут Радомир, мне 29 лет, Я Backend Dev')