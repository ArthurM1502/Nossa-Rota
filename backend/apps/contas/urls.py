from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import CadastroView, LoginView, PerfilView


urlpatterns = [
    path('cadastro/', CadastroView.as_view(), name='cadastro'),
    path('login/', LoginView.as_view(), name='login'),
    path('login/renovar/', TokenRefreshView.as_view(), name='login-renovar'),
    path('perfil/', PerfilView.as_view(), name='perfil'),
]