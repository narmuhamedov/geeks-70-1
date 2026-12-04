"""
URL configuration for main project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static

from blog.views import hello_world_view, about_me_view, blog_mem_view, blog_mem_detail_view, create_blog_view, update_blog_view, delete_blog_view
from cars.views import car_list_view

from users.views import register_view, auth_login_view, auth_logout_view, profile_view


urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello_world/', hello_world_view),
    path('about_me/', about_me_view),
   
    path('blog_mem/', blog_mem_view),
    path('blog_mem/<int:id>/', blog_mem_detail_view),
    path('blog_mem/<int:id>/update/', update_blog_view),
    path('blog_mem/<int:id>/delete/', delete_blog_view),
    
    path('cars_list/', car_list_view),
    
    path('create_blog/', create_blog_view),

    path('register/', register_view),
    path('login/', auth_login_view),
    path('logout/', auth_logout_view),
    path('profile/', profile_view),

]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
