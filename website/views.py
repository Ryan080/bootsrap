from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from .models import Category, Post, Profile, Comment, About, Upload, Course
from .forms import PostForm, ProfileForm, CommentForm, ContactForm
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from django.core.mail import send_mail
from django.conf import settings
#from django.contrib.auth.decorators import login_required

#@login_required

class TemplateView(ListView):
   model = Post
   template_name = 'success.html'
   #ordering = ['-id'] #To put your last post first
   #ordering = ['-post_date'] #To filter the latest post to the top by date
   context_object_name = 'posts'  # Name for the main context variable

class IndexView(ListView):
   model = Course
   template_name = 'index.html'
   #ordering = ['-id'] #To put your last post first
   #ordering = ['-post_date'] #To filter the latest post to the top by date
   context_object_name = 'courses'  # Name for the main context variable

   def get_context_data(self, **kwargs):
        # Get default context data (e.g., 'posts')
        context = super().get_context_data(**kwargs)
        context['posts'] = Post.objects.all()
        return context

class HomeView(ListView):
   model = Post
   template_name = 'home.html'
   ordering = ['-id'] #To put your last post first
   ordering = ['-post_date'] #To filter the latest post to the top by date
   context_object_name = 'posts'     # Set the context name to 'posts

   def get_context_data(self, **kwargs):
        # Get default context data (e.g., 'posts')
        context = super().get_context_data(**kwargs)
        
        # Add additional context from other models (e.g., 'products')
        context['profiles'] = Profile.objects.all()
        context['abouts'] = About.objects.all()
        context['uploads'] = Upload.objects.all() 
        context['form'] = ContactForm() #email
        return context
   
   def post(self, request, *args, **kwargs):
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            # Sending email
            send_mail(
                f'Contact Form Submission from {name}',  # Subject
                message,  # Message
                settings.DEFAULT_FROM_EMAIL,  # From email
                [settings.RECIPIENT_EMAIL],  # To email
                fail_silently=False,
            )
            return redirect('success')  # Redirect after successful submission

        context = self.get_context_data(form=form)
        return self.render_to_response(context)
   


class AddPostView(CreateView):
   model = Post
   template_name = 'add_post.html'

   #fields = '__all__' #how to add all fields from models.py
   fields = ['title', 'title_tag', 'author', 'category', 'body'] # how to add specific fields from models.py

class DjangoDetailView(DetailView):
    model = Course
    template_name = 'django-detail.html'

    def get_object(self, queryset=None):
        # Use the primary key (pk) from the URL to get the Post object
        return get_object_or_404(Course, pk=self.kwargs['pk'])

    def get_context_data(self, **kwargs):
       context = super().get_context_data(**kwargs)
       context['posts'] = Post.objects.all()
       return context

       

class ArticleDetailView(DetailView):
    model = Post
    template_name = 'article.html'
    context_object_name = 'post' #Used to change object_list to Post in the template

    def get_object(self, queryset=None):
        # Use the primary key (pk) from the URL to get the Post object
        pk = self.kwargs.get("pk")
        return get_object_or_404(Post, id=pk)
       # return get_object_or_404(Post, pk=self.kwargs['pk'])
    
    def get_context_data(self, **kwargs):
        # Get default context data (e.g., 'posts')
        context = super().get_context_data(**kwargs)
        
        # Add additional context from other models (e.g., 'products')
        context['posts'] = Post.objects.all()
        context['comment_form'] = CommentForm()
        context['comments'] = Comment.objects.filter(post=self.object)  # All comments for this post
      #   context['comments'] = self.object.comments.all()  # Fetch related comments
        return context
    
    def post(self, request, *args, **kwargs):
        # Handle the form submission
        self.object = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            # Save the comment and link it to the current post
            comment = form.save(commit=False)
            comment.post = self.get_object()  # Link to the current post
            comment.save()
            return redirect('article', pk=self.object.pk)  # Redirect to the same page to clear the form
        
        # If the form is invalid, re-render the page with form errors
        context = self.get_context_data(comment_form=form)
        return self.render_to_response(context)



# class AddCommentView(CreateView):
#    model = Comment
#    form_class = CommentForm
#    template_name = 'comment.html'
#    def form_valid(self, form):
#       form.instance.post_id = self.kwargs['pk']
#       return super().form_valid(form)
#    success_url = reverse_lazy('home')
   

   #  def get_context_data(self, **kwargs):
   #      context = super().get_context_data(**kwargs)
   #      context['related_posts'] = Post.objects.exclude(pk=self.object.pk)  # Get all posts except the current one
   #      return context
    

# class PostDetailView(DetailView):
#     model = Post
#     template_name = 'post_detail.html'
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['related_posts'] = Post.objects.exclude(pk=self.object.pk)  # Get all posts except the current one
#         return context



# class ArticleDetailView(DetailView):
#    model = Post
#    template_name = 'article.html'
#    def get_object(self):
#         posts = Post.objects.get(pk=self.kwargs['pk'])
#         return posts

class AddProfileView(CreateView):
   model = Profile
   form_class = ProfileForm
   template_name = 'profile.html'

   def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


def CategoryView(request, cats):
    category_posts = Post.objects.filter(category=cats)
    context ={
        'cats': cats,
        'category_posts': category_posts
        }
    return render(request, 'categories.html', context)

   
class AddCategoryView(CreateView):
   model = Category
   template_name = 'add_category.html'
   fields = '__all__'
   
   
class UpdatePostView(UpdateView):
    model = Post
    form_class = PostForm
    #form_class = EditForm
    template_name = 'update_post.html'
    #fields = ['title', 'title_tag', 'body']

class DeletePostView(DeleteView):
   model = Post
   template_name = 'delete_post.html'
   success_url = reverse_lazy('home')
   


def django_home(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'django_home.html', context)



def django(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'django.html', context)

def path_image(request):
   return render(request, 'path_image.html', {})

def blog1a(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog1a.html', context)

def blog1b(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog1b.html', context)

def blog1c(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog1c.html', context)

def blog1d(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog1d.html', context)

def blog1e(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog1e.html', context)


def blog1f(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog1f.html', context)

def blog2(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog2.html', context)

def blog2b(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog2b.html', context)

def blog3(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog3.html', context)

def blog4(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog4.html', context)

def blog5(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog5.html', context)

def blog6(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog6.html', context)


def blog6b(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog6b.html', context)


def blog6c(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog6c.html', context)

def blog7(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog7.html', context)

def blog7b(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog7b.html', context)

def blog8(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog8.html', context)

def blog9(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog9.html', context)

def blog9b(request):
   posts = Post.objects.all()

   context = {
      'posts': posts,
   }
   return render(request, 'blog9b.html', context)

