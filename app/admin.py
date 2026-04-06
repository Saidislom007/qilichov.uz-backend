from django.contrib import admin
from .models import *


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'year', 'pages')
    search_fields = ('title', 'author')
    list_filter = ('year',)
    
    

@admin.register(AudioBook)
class AudioBookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'year', 'duration')
    search_fields = ('title', 'author')
    list_filter = ('year',)
    
    
    

from django.contrib import admin
from .models import Genre


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)