from django.db.models import Q
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from common.permissions import perfil_do_usuario
from .models import Etapa, Pedido
from .serializers import EtapaSerializer, MovimentarPedidoSerializer, PedidoSerializer
from .services import movimentar_pedido


class EtapaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Etapa.objects.all()
    serializer_class = EtapaSerializer
    permission_classes = [permissions.IsAuthenticated]
    pagination_class = None


class PedidoViewSet(viewsets.ModelViewSet):
    serializer_class = PedidoSerializer
    permission_classes = [permissions.IsAuthenticated]
    http_method_names = ['get', 'post', 'patch', 'head', 'options']

    def get_queryset(self):
        perfil = perfil_do_usuario(self.request.user)
        if not perfil:
            return Pedido.objects.none()

        return (
            Pedido.objects.select_related(
                'conexao',
                'empresa',
                'responsavel_atual',
                'etapa_atual',
            )
            .prefetch_related('pecas', 'historico')
            .filter(
                Q(empresa=perfil)
                | Q(responsavel_atual=perfil)
                | Q(historico__responsavel=perfil)
            )
            .distinct()
        )

    @action(detail=True, methods=['post'], url_path='movimentar')
    def movimentar(self, request, pk=None):
        pedido = self.get_object()
        serializer = MovimentarPedidoSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        perfil = perfil_do_usuario(request.user)
        movimentar_pedido(
            pedido=pedido,
            movido_por=perfil,
            etapa_destino=serializer.validated_data['etapa_destino'],
            responsavel=serializer.validated_data.get('responsavel'),
            observacao=serializer.validated_data.get('observacao', ''),
        )

        pedido.refresh_from_db()
        return Response(PedidoSerializer(pedido, context={'request': request}).data, status=status.HTTP_200_OK)