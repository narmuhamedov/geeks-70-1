from django.contrib import admin
from . import models


@admin.register(models.Blog)
class BlogAdmin(admin.ModelAdmin):
    exclude = ('views',)




# from blog.models import Blog




# admin.site.register(Blog)