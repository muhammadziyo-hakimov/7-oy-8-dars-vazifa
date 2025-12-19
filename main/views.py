from django.shortcuts import render, get_object_or_404

from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework import status

from .models import Book, Article, Author, Post
from .serializers import BookSerializer, ArticleSerializer, AuthorSerializer, PostSerializer

class BookViewSet(ViewSet):
    def list(self, request):
        queryset = Book.objects.all()
        ser = BookSerializer(queryset, many=True)
        return Response(ser.data)
    
    def retrieve(self, request, pk=None):
        book = get_object_or_404(Book, pk=pk)
        ser = BookSerializer(book)
        return Response(ser.data)
    
    def create(self, request):
        ser = BookSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
    

class ArticleViewSet(ViewSet):
    def list(self, request):
        queryset = Article.objects.all()
        ser = ArticleSerializer(queryset, many=True)
        return Response(ser.data)
    
    def retrieve(self, request, pk=None):
        article = get_object_or_404(Article, pk=pk)
        ser = ArticleSerializer(article)
        return Response(ser.data)
    
    def create(self, request):
        ser = ArticleSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
    

class AuthorViewSet(ViewSet):
    def list(self, request):
        queryset = Author.objects.all()
        ser = AuthorSerializer(queryset, many=True)
        return Response(ser.data)
    
    def retrieve(self, request, pk=None):
        author = get_object_or_404(Author, pk=pk)
        ser = AuthorSerializer(author)
        return Response(ser.data)
    
    def create(self, request):
        ser = AuthorSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
    

class PostViewSet(ViewSet):
    def list(self, request):
        queryset = Post.objects.all()
        ser = PostSerializer(queryset, many=True)
        return Response(ser.data)
    
    def retrieve(self, request, pk=None):
        post = get_object_or_404(Post, pk=pk)
        ser = PostSerializer(post)
        return Response(ser.data)
    
    def create(self, request):
        ser = PostSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
    



    
