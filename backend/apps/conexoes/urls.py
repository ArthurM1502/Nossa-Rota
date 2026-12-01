from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import ConexaoViewSet

router = DefaultRouter()
router.register('', ConexaoViewSet, basename='conexao')

urlpatterns = [path('', include(router.urls)),]