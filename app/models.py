from django.db import models



class Genre(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=255, verbose_name="Kitob nomi")
    author = models.CharField(max_length=255, verbose_name="Muallif")
    year = models.PositiveIntegerField(verbose_name="Chiqqan yili")
    pages = models.PositiveIntegerField(verbose_name="Betlar soni")
    image = models.ImageField(upload_to='books/images/', verbose_name="Kitob rasmi")
    pdf_file = models.FileField(upload_to='books/pdfs/', blank=True, null=True)
    description = models.TextField(verbose_name="Kitob haqida")
    created_at = models.DateTimeField(auto_now_add=True)
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, related_name='books')

    class Meta:
        ordering = ['-id']
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar"

    def __str__(self):
        return self.title
    
    
    

class AudioBook(models.Model):
    title = models.CharField(max_length=255, verbose_name="Audiokitob nomi")
    author = models.CharField(max_length=255, verbose_name="Muallif")
    year = models.PositiveIntegerField(verbose_name="Chiqqan yili")
    duration = models.CharField(max_length=50, verbose_name="Davomiyligi", blank=True, null=True)
    image = models.ImageField(upload_to='audiobooks/images/', verbose_name="Audiokitob rasmi")
    audio_file = models.FileField(upload_to='audiobooks/audio/', verbose_name="MP3 fayl")
    description = models.TextField(verbose_name="Audiokitob haqida")
    created_at = models.DateTimeField(auto_now_add=True)
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, related_name='audiobooks')

    class Meta:
        ordering = ['-id']
        verbose_name = "Audiokitob"
        verbose_name_plural = "Audiokitoblar"

    def __str__(self):
        return self.title