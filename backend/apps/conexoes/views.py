from django.db.models import ProtectedError, Q
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import mixins, permissions, serializers, viewsets

from common.pagination import PaginaPadrao
from common.permissions import SomenteInteressadoApaga, perfil_do_usuario

from .filters import ConexaoFilter
from .models import Conexao
from .serializers import ConexaoSerializer


class ConexaoViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    serializer_class = ConexaoSerializer
    pagination_class = PaginaPadrao
    permission_classes = [permissions.IsAuthenticated, SomenteInteressadoApaga]
    filter_backends = [DjangoFilterBackend]
    filterset_class = ConexaoFilter

    def get_queryset(self):
        perfil = perfil_do_usuario(self.request.user)
        if perfil is None:
            return Conexao.objects.none()
        return Conexao.objects.filter(
            Q(interessado=perfil) | Q(anuncio__anunciante=perfil) | Q(servico__prestador=perfil)
        ).select_related('interessado', 'anuncio__anunciante', 'servico__prestador')

    def perform_create(self, serializer):
        serializer.save(interessado=perfil_do_usuario(self.request.user))

    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError:
            raise serializers.ValidationError(
                {'detail': 'Esta conexão já originou pedidos e não pode ser apagada.'}
            )