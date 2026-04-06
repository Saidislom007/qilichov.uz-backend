from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class News(models.Model):
    title = models.CharField(max_length=255, verbose_name="Yangilik sarlavhasi")
    image = models.ImageField(upload_to='news/images/', verbose_name="Yangilik rasmi")
    content = models.TextField(verbose_name="Yangilik matni")
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='news')

    class Meta:
        ordering = ['-id']
        verbose_name = "Yangilik"
        verbose_name_plural = "Yangiliklar"

    def __str__(self):
        return self.title
    
    