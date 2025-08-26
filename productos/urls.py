from django.urls import path
from .views import ProductoAPIView, ProductoDetailAPIView

urlpatterns = [
    path('', ProductoAPIView.as_view(), name='producto-list'),
    path('<int:pk>/', ProductoDetailAPIView.as_view(), name='producto-detail'),
]