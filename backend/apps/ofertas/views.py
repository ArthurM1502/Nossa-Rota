from django.db.models import ProtectedError, Q
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import permissions, serializers, viewsets

from common.pagination import PaginaPadrao
from common.permissions import (
    DonoOuSomenteLeitura,
    PodePublicarAnuncio,
    PodePublicarServico,
    perfil_do_usuario,
)

from .models import Anuncio, Servico
from .serializers import AnuncioSerializer, ServicoSerializer
from .filters import AnuncioFilter, ServicoFilter

MENSAGEM_PROTEGIDO = (
    'Este item tem pedidos em andamento e não pode ser apagado. '
    'Desative-o com ativo=false.'
)


class AnuncioViewSet(viewsets.ModelViewSet):
    serializer_class = AnuncioSerializer
    pagination_class = PaginaPadrao
    permission_classes = [
        permissions.IsAuthenticatedOrReadOnly,
        PodePublicarAnuncio,
        DonoOuSomenteLeitura,
    ]
    filter_backends = [DjangoFilterBackend]
    filterset_class = AnuncioFilter     # no ServicoViewSet, ServicoFilter

    def get_queryset(self):
        perfil = perfil_do_usuario(self.request.user)
        filtro = Q(ativo=True)
        if perfil is not None:
            filtro |= Q(anunciante=perfil)
        return (
            Anuncio.objects.filter(filtro)
            .select_related('anunciante__cidade', 'categoria', 'unidade')
            .prefetch_related('modalidades_entrega')
        )

    def perform_create(self, serializer):
        serializer.save(anunciante=perfil_do_usuario(self.request.user))

    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError:
            raise serializers.ValidationError({'detail': MENSAGEM_PROTEGIDO})


class ServicoViewSet(viewsets.ModelViewSet):
    serializer_class = ServicoSerializer
    pagination_class = PaginaPadrao
    permission_classes = [
        permissions.IsAuthenticatedOrReadOnly,
        PodePublicarServico,
        DonoOuSomenteLeitura,
    ]
    filter_backends = [DjangoFilterBackend]
    filterset_class = ServicoFilter     # no ServicoViewSet, ServicoFilter

    def get_queryset(self):
        perfil = perfil_do_usuario(self.request.user)
        filtro = Q(ativo=True)
        if perfil is not None:
            filtro |= Q(prestador=perfil)
        return Servico.objects.filter(filtro).select_related(
            'prestador__cidade', 'categoria'
        )

    def perform_create(self, serializer):
        serializer.save(prestador=perfil_do_usuario(self.request.user))

    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError:
            raise serializers.ValidationError({'detail': MENSAGEM_PROTEGIDO})