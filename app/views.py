from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *
from .serializers import *
from django.db.models import Q

@api_view(['GET'])
def home_books_api(request):
    books = Book.objects.all()[:6]
    serializer = BookSerializer(books, many=True, context={'request': request})
    return Response(serializer.data)


@api_view(['GET'])
def book_list_api(request):
    query = request.GET.get('q')  # 🔥 ?q=matematika

    books = Book.objects.all()

    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        )

    serializer = BookSerializer(books, many=True, context={'request': request})
    return Response(serializer.data)

@api_view(['GET'])
def book_detail_api(request, pk):
    book = get_object_or_404(Book, pk=pk)
    serializer = BookSerializer(book, context={'request': request})
    return Response(serializer.data)




@api_view(['GET'])
def home_audiobooks_api(request):
    audiobooks = AudioBook.objects.all()[:6]
    serializer = AudioBookSerializer(audiobooks, many=True, context={'request': request})
    return Response(serializer.data)


@api_view(['GET'])
def audiobook_list_api(request):
    query = request.GET.get('q')

    audiobooks = AudioBook.objects.all()

    if query:
        audiobooks = audiobooks.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        )

    serializer = AudioBookSerializer(audiobooks, many=True, context={'request': request})
    return Response(serializer.data)

@api_view(['GET'])
def audiobook_detail_api(request, pk):
    audiobook = get_object_or_404(AudioBook, pk=pk)
    serializer = AudioBookSerializer(audiobook, context={'request': request})
    return Response(serializer.data)


@api_view(['GET'])
def genre_list_api(request):
    genres = Genre.objects.all()
    serializer = GenreSerializer(genres, many=True)
    return Response(serializer.data)
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book, AudioBook
from .serializers import BookSerializer, AudioBookSerializer
from django.db.models import Q

@api_view(['GET'])
def unified_search_api(request):
    """
    🔥 Pro search: Kitob va AudioBook ni title yoki author bo'yicha qidiradi
    ?q=muallif yoki kitob nomi
    """
    query = request.GET.get('q', '').strip()  # bo'sh query ni oldini oladi
    
    if not query:
        return Response({'books': [], 'audiobooks': [], 'total_books': 0, 'total_audiobooks': 0})

    # Books filter: title yoki author
    books = Book.objects.filter(
        Q(title__icontains=query) | Q(author__icontains=query)
    )
    book_serializer = BookSerializer(books, many=True, context={'request': request})

    # AudioBooks filter: title yoki author
    audiobooks = AudioBook.objects.filter(
        Q(title__icontains=query) | Q(author__icontains=query)
    )
    audiobook_serializer = AudioBookSerializer(audiobooks, many=True, context={'request': request})

    return Response({
        'books': book_serializer.data,
        'audiobooks': audiobook_serializer.data,
        'total_books': books.count(),
        'total_audiobooks': audiobooks.count()
    })