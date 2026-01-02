from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from datetime import datetime, date
from ckeditor.fields import RichTextField
from ckeditor_uploader.fields import RichTextUploadingField

  
class Post(models.Model):
    title = models.CharField(max_length=250)
    username = models.CharField(max_length=50, db_default="User")
    title_one = models.CharField(max_length=250, default="add sub title")
    title_tag = models.CharField(max_length=250, default="read more")
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    body = RichTextUploadingField(max_length=2000000, blank=True, null=True)
    post_date = models.DateField(auto_now_add=True)
    category = models.CharField(max_length=250, default="tutorial")
    profile = models.CharField(max_length=250, default="Service Galary")

    def __str__(self):
        return self.title + ' | ' + str(self.author)
    def get_absolute_url(self):
        #return reverse('article', args=(str(self.id))) #returning to other page other than home
        return reverse('home')      #return to home page  

class Course(models.Model):
    title = models.CharField(max_length=250)
    title_one = models.CharField(max_length=250, default="add sub title")
    title_tag = models.CharField(max_length=250, default="read more")
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    body = RichTextUploadingField(max_length=2000000, blank=True, null=True)
    post_date = models.DateField(auto_now_add=True)
    category = models.CharField(max_length=250, default="tutorial")
    profile = models.CharField(max_length=250, default="Service Galary")

    def __str__(self):
        return self.title + ' | ' + str(self.author)
    def get_absolute_url(self):
        #return reverse('article', args=(str(self.id))) #returning to other page other than home
        return reverse('home')      #return to home page  
  
    
class Comment(models.Model):
    post = models.ForeignKey(Post, related_name="comments", on_delete=models.CASCADE)
    name = models.CharField(max_length=500)
    text = RichTextUploadingField(max_length=2000000, blank=True, null=True, default = 'enter text')
    date_added = models.DateTimeField(auto_now_add=True)

class Upload(models.Model):
    image=models.ImageField(upload_to='images/', null=True, blank=True)
    image1=models.ImageField(upload_to='images/', null=True, blank=True)
    image2=models.ImageField(upload_to='images/', null=True, blank=True)
    image3=models.ImageField(upload_to='images/', null=True, blank=True)
    image4=models.ImageField(upload_to='images/', null=True, blank=True)
    image5=models.ImageField(upload_to='images/', null=True, blank=True)
    body = RichTextUploadingField(max_length=2000000, blank=True, null=True)

class Profile(models.Model):
    service = RichTextUploadingField(max_length=2000000, blank=True, null=True, default = 'enter text')
    contact = RichTextUploadingField(max_length=2000000, blank=True, null=True, default = 'enter text')
    body = RichTextUploadingField(max_length=2000000, blank=True, null=True, default = 'enter text')


class Category(models.Model):
    name = models.CharField(max_length=250)

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('home')
    
class About(models.Model):
    title = models.CharField(max_length=250)
    body = RichTextUploadingField(max_length=2000000, blank=True, null=True)
    def __str__(self):
        return self.title
 