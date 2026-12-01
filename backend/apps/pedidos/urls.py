from rest_framework.routers import SimpleRouter

from .views import EtapaViewSet, PedidoViewSet

router = SimpleRouter()
router.register('etapas', EtapaViewSet, basename='etapa')
router.register('pedidos', PedidoViewSet, basename='pedido')

urlpatterns = router.urls