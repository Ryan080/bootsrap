from django.contrib import admin
from .models import Category, Profile, Post, Comment, About, Upload, Course

admin.site.register(Profile)
admin.site.register(Post)
admin.site.register(Category)
admin.site.register(Comment)
admin.site.register(About)
admin.site.register(Upload)
admin.site.register(Course)
