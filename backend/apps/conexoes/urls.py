from rest_framework.routers import SimpleRouter

from .views import ConexaoViewSet

router = SimpleRouter()
router.register('conexoes', ConexaoViewSet, basename='conexao')

urlpatterns = router.urls