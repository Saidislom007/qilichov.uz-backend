import rest_framework.generics
from .models import News
from .serializers import NewsSerializer

class NewsListAPIView(rest_framework.generics.ListAPIView):
    queryset = News.objects.all()
    serializer_class = NewsSerializer
    
class NewsDetailAPIView(rest_framework.generics.RetrieveAPIView):
    queryset = News.objects.all()
    serializer_class = NewsSerializer