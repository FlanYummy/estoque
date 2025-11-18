from django.urls import path
from .views import criar_venda

urlpatterns = [
    path('vendas/criar/', criar_venda, name='criar_venda'),
]