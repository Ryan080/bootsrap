from .models import Category, Post, Profile, Comment
from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)


class CreateUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

#cats = [('tutorial', 'tutorial'), ('ryankleen', 'ryankleen')] Hard coding


choices = Category.objects.all().values_list('name', 'name')

choice_list = []

for item in  choices:
    choice_list.append(item)


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('service', 'contact', 'body')
        
        widgets = {
            'service' : forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter nav:' }),
            'contact' : forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter your post here:'}),
            'body' : forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter your post here:'}),
        }

    
#Add post and edit post forms

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'title_one', 'profile', 'title_tag', 'author', 'category', 'body')

        widgets = {
            'title' : forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter the Title here:' }),
            'title_one' : forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter the Sub Title here:' }),
            'profile' : forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter the Sub profile here:' }),
            'title_tag' : forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'The default title is RyanKing, you can change it if you want:' }),
            'author' : forms.Select(attrs={'class': 'form-control'}),
            'category' : forms.Select(choices=choice_list, attrs={'class': 'form-control'}),
            'body' : forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter your post here:'}),
            #'bio' : forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter your post here:'}),
        }




class CommentForm(forms.ModelForm):
    text = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',  # Bootstrap class for responsiveness
            'rows': 1,
            'style': 'resize: none; width: 100%;'
        })
    )

    class Meta:
        model = Comment
        fields = ['text']  # This should match the field name in your model






    

    