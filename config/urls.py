
from django.contrib import admin
from django.urls import path

from rest_framework.routers import DefaultRouter
from main.views import BookViewSet, ArticleViewSet, AuthorViewSet, PostViewSet

router = DefaultRouter()
router.register("books", BookViewSet, basename='book')
router.register("articles", ArticleViewSet, basename='article')
router.register("authors", AuthorViewSet, basename='author')
router.register("posts", PostViewSet, basename='post')



urlpatterns = [
    path('admin/', admin.site.urls),
] + router.urls
