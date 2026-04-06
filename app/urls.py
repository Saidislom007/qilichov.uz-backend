from django.urls import path
from .views import (
    home_books_api,
    book_list_api,
    book_detail_api,
    home_audiobooks_api,
    audiobook_list_api,
    audiobook_detail_api,
    genre_list_api,
    unified_search_api
)

urlpatterns = [
    path('search/', unified_search_api, name='unified-search'),
    # Books
    path('books/home/', home_books_api, name='home-books'),
    path('books/', book_list_api, name='book-list'),
    path('books/<int:pk>/', book_detail_api, name='book-detail'),

    # Audiobooks
    path('audiobooks/home/', home_audiobooks_api, name='audiobook-home'),
    path('audiobooks/', audiobook_list_api, name='audiobook-list'),
    path('audiobooks/<int:pk>/', audiobook_detail_api, name='audiobook-detail'),

    # Genres
    path('genres/', genre_list_api, name='genre-list'),
]