from django.urls import path
from . import views


urlpatterns = [
    path('hello_world/', views.hello_world_view, name='hello'),
    path('about_me/', views.about_me_view, name='about'),   
    path('', views.blog_mem_view, name='mem'),
    path('blog_mem/<int:id>/', views.blog_mem_detail_view, name='blog_detail'),
    path('blog_mem/<int:id>/update/', views.update_blog_view, name='update_blog'),
    path('blog_mem/<int:id>/delete/', views.delete_blog_view, name='delete_blog'),
    path('create_blog/', views.create_blog_view, name='create_blog'),
    path('search/', views.search_view, name='search'),
]




