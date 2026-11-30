from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import CadastroView, PerfilView


urlpatterns = [
    path('cadastro/', CadastroView.as_view(), name='cadastro'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('login/renovar/', TokenRefreshView.as_view(), name='login-renovar'),
    path('perfil/', PerfilView.as_view(), name='perfil'),
]