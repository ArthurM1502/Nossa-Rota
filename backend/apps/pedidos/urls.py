from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import EtapaViewSet, PedidoViewSet

router = DefaultRouter()
router.register('etapas', EtapaViewSet, basename='etapa')
router.register('', PedidoViewSet, basename='pedido')

urlpatterns = [
    path('', include(router.urls)),
]