from django.contrib import admin # type: ignore
from .models import Post, Comment, Category, Profile

admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Category)
admin.site.register(Profile)
