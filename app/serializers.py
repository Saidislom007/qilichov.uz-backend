from rest_framework import serializers
from .models import *


from rest_framework import serializers
from .models import *


class BookSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    pdf_file = serializers.SerializerMethodField()

    class Meta:
        model = Book
        fields = [  # <--- This was slightly pushed to the right (extra space)
            'id',
            'title',
            'author',
            'year',
            'pages',
            'genre',
            'image',
            'pdf_file',
            'description',
        ]

    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None

    def get_pdf_file(self, obj):
        request = self.context.get('request')
        if obj.pdf_file and request:
            return request.build_absolute_uri(obj.pdf_file.url)
        return None

class AudioBookSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    audio_file = serializers.SerializerMethodField()

    class Meta:
        model = AudioBook
        fields = [
            'id',
            'title',
            'author',
            'year',
            'duration',
            'genre',
            'image',
            'audio_file',
            'description',
            'created_at',
        ]

    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None

    def get_audio_file(self, obj):
        request = self.context.get('request')
        if obj.audio_file and request:
            return request.build_absolute_uri(obj.audio_file.url)
        return None
    
    
class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name']