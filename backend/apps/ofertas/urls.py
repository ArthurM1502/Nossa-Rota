from rest_framework.routers import SimpleRouter

from .views import AnuncioViewSet, ServicoViewSet

router = SimpleRouter()
router.register('anuncios', AnuncioViewSet, basename='anuncio')
router.register('servicos', ServicoViewSet, basename='servico')

urlpatterns = router.urls