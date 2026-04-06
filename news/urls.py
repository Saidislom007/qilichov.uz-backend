from django.urls import path
from .views import NewsListAPIView,NewsDetailAPIView

urlpatterns = [
    path('all/', NewsListAPIView.as_view(), name='news-list'),
    path('<int:pk>/', NewsDetailAPIView.as_view(), name='news-detail'),
]