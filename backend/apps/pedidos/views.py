from django.db.models import Q
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import mixins, permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from common.pagination import PaginaPadrao
from common.permissions import PodeCriarPedido, perfil_do_usuario

from .filters import PedidoFilter
from .models import Etapa, Pedido
from .serializers import (
    EtapaSerializer,
    MovimentarPedidoSerializer,
    PedidoCriarSerializer,
    PedidoSerializer,
)
from .services import movimentar_pedido


class EtapaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Etapa.objects.all()
    serializer_class = EtapaSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None


class PedidoViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    pagination_class = PaginaPadrao
    permission_classes = [permissions.IsAuthenticated, PodeCriarPedido]
    filter_backends = [DjangoFilterBackend]
    filterset_class = PedidoFilter

    def get_serializer_class(self):
        if self.action == 'create':
            return PedidoCriarSerializer
        if self.action == 'movimentar':
            return MovimentarPedidoSerializer
        return PedidoSerializer

    def get_queryset(self):
        perfil = perfil_do_usuario(self.request.user)
        if perfil is None:
            return Pedido.objects.none()
        return (
            Pedido.objects.filter(
                Q(empresa=perfil)
                | Q(responsavel_atual=perfil)
                | Q(historico__responsavel=perfil)
                | Q(conexao__interessado=perfil)
                | Q(conexao__anuncio__anunciante=perfil)
                | Q(conexao__servico__prestador=perfil)
            )
            .select_related('empresa', 'responsavel_atual', 'etapa_atual')
            .prefetch_related('pecas', 'historico')
            .distinct()
        )

    def perform_create(self, serializer):
        serializer.save(empresa=perfil_do_usuario(self.request.user))

    @action(detail=True, methods=['post'])
    def movimentar(self, request, pk=None):
        pedido = self.get_object()
        dados = MovimentarPedidoSerializer(data=request.data)
        dados.is_valid(raise_exception=True)
        movimentar_pedido(
            pedido=pedido,
            movido_por=perfil_do_usuario(request.user),
            etapa_destino=dados.validated_data['etapa_destino'],
            responsavel=dados.validated_data.get('responsavel'),
            observacao=dados.validated_data['observacao'],
        )
        pedido.refresh_from_db()
        return Response(PedidoSerializer(pedido, context={'request': request}).data)