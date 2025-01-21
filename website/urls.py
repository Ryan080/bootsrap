from django.urls import path
from . import views
from .views import TemplateView, IndexView, DjangoDetailView, CategoryView, AddCategoryView, DeletePostView, UpdatePostView, HomeView, ArticleDetailView, AddPostView, AddProfileView
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns


urlpatterns = [
    #path('', views.home, name="home"),
    # path('base', views.base, name='base'),
    path('', HomeView.as_view(), name="home"),
    path('index', IndexView.as_view(), name="index"),
    path('profile', AddProfileView.as_view(), name="profile"),
    # path('comment/<int:pk>/', AddCommentView.as_view(), name="comment"),
    path('article/<int:pk>/', ArticleDetailView.as_view(), name="article"),
    path('django_detail/<int:pk>/', DjangoDetailView.as_view(), name="django-detail"),
    path('add_post', AddPostView.as_view(), name="add_post"),
    path('article/edit/<int:pk>/', UpdatePostView.as_view(), name="update"),
    path('article/<int:pk>/remove', DeletePostView.as_view(), name="delete"),
    path('add_category', AddCategoryView.as_view(), name="add_category"),
    path('category/<str:cats>/', CategoryView, name='category'),
    path('success/', TemplateView.as_view(template_name='success.html'), name='success'),  # Success page
    path('django_home',views.django_home, name="django-home"),
    path('django',views.django, name="django"),
    path('image',views.path_image, name="image"),
    path('blog1a',views.blog1a, name="blog1a"),
    path('blog1b',views.blog1b, name="blog1b"),
    path('blog1c',views.blog1c, name="blog1c"),
    path('blog1d', views.blog1d, name="blog1d"),
    path('blog1e', views.blog1e, name="blog1e"),
    path('blog1f', views.blog1f, name="blog1f"),
    path('blog2', views.blog2, name="blog2"),
    path('blog2b', views.blog2b, name="blog2b"),
    path('blog3', views.blog3, name="blog3"),
    path('blog4', views.blog4, name="blog4"),
    path('blog5', views.blog5, name="blog5"),
    path('blog6', views.blog6, name="blog6"),
    path('blog6b', views.blog6b, name="blog6b"),
    path('blog6c', views.blog6c, name="blog6c"),
    path('blog7', views.blog7, name="blog7"),
    path('blog7b', views.blog7b, name="blog7b"),
    path('blog8', views.blog8, name="blog8"),
    path('blog9', views.blog9, name="blog9"),
    path('blog9b', views.blog9b, name="blog9b"),
    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
    urlpatterns += staticfiles_urlpatterns()