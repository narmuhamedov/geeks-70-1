from django.urls import path
from . import views


urlpatterns = [
    path('hello_world/', views.HelloWorldView.as_view(), name='hello'),
    path('about_me/', views.AboutMeView.as_view(), name='about'),   
    path('', views.BlogMemView.as_view(), name='mem'),
    path('blog_mem/<int:id>/', views.BlogMemDetailView.as_view(), name='blog_detail'),
    path('blog_mem/<int:id>/update/', views.UpdateBlogView.as_view(), name='update_blog'),
    path('blog_mem/<int:id>/delete/', views.DeleteBlogView.as_view(), name='delete_blog'),
    path('create_blog/', views.CreateBlogView.as_view(), name='create_blog'),
    path('search/', views.SearchView.as_view(), name='search'),
]




